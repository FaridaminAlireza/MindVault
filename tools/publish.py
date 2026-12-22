"""Bring new and changed notes from second_brain/ to wiki_public/ (the public website).

Usage (from anywhere):
    python3 tools/publish.py            # dry run: list what would change, change nothing
    python3 tools/publish.py --write    # copy the listed notes into wiki_public/
    python3 tools/publish.py --write --force "Mathematics/Calculus/index.md"
                                        # also overwrite a hand-edited public note
    python3 tools/publish.py --write --delete
                                        # also remove public notes deleted from the vault
    python3 tools/publish.py --init     # record the current state as "published" (done
                                        # once on 22 Dec 2026; rerun only to reset)

Then commit and push; GitHub rebuilds the site:
    git add wiki_public tools/logs/publish_state.json && git commit -m "Update wiki" && git push

How it decides
- Only notes whose second_brain text changed since the last publish (or that are new) are
  considered. The fingerprints are kept in tools/logs/publish_state.json.
- Never published: the files in EXCLUDE and the folders in EXCLUDE_DIRS below.
- Every copied note is made public-ready:
  * personal/career content removed with public_strip.strip (interview questions etc.)
  * [[Home]] links become [[index|Home]] (the site's home page is index.md)
  * links to unpublished notes become plain text; a list item that is only such a link
    is dropped
- Skipped, with a message:
  * HAND-EDITED: the public copy was edited by hand (it differs from what this script
    would produce). Review it yourself, or pass --force "<path>" to overwrite.
  * PUBLIC CHANGED: someone edited the public copy after the last publish.
- CHECK lines: words that may be personal (interview, thesis, local paths, TODO...) found in
  a note about to be published. Nothing is removed for these: read the note and decide.
- Notes deleted from second_brain are listed; they are removed from wiki_public only with
  --delete.
- Images and other attachments are copied when new or changed.
- second_brain/Home.md is published as wiki_public/index.md (the site's home page): it gets
  the site title (HOME_TITLE) and loses its "# Home" heading, which the page title replaces.
- About.md exists only in wiki_public and is never touched.
Standard library only.
"""
import hashlib
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from public_strip import strip  # noqa: E402

V = os.environ.get("MINDVAULT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SB, WP = os.path.join(V, "second_brain"), os.path.join(V, "wiki_public")
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "publish_state.json")

# Never published (paths relative to second_brain/)
EXCLUDE = {
    "reading_list.md",
    "reading_list_leisure.md",
    # source files are empty (see Repetition review.md)
    "Mathematics/Calculus/Integration by substitution (code).md",
    "Mathematics/Trigonometry/Rotation formula (code).md",
    "Applied mathematics/Geometry processing/Plane formula.md",
}
EXCLUDE_DIRS = {"Templates", "To do"}  # top-level folders; hidden folders (.obsidian) are always skipped
PUBLIC_ONLY = {"About.md"}
RENAME = {"Home.md": "index.md"}  # vault path -> public path
HOME_TITLE = "Welcome to my MindVault"  # title of the site's home page

PERSONAL = re.compile(
    r"interview|thesis|Ottawa|UvA|~/|MindVault/|animal_tracking|/Users/|TODO|"
    r"\byour (earlier|own|book|notes|work|thesis|cv)\b",
    re.I,
)
LINK = re.compile(r"\[\[([^\]|#]*)(#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def md5(data):
    return hashlib.md5(data if isinstance(data, bytes) else data.encode()).hexdigest()


def files(root, skip_dirs=()):
    """Relative paths of all files under root, skipping hidden folders and skip_dirs."""
    out = []
    for dp, ds, fs in os.walk(root):
        rel_dp = os.path.relpath(dp, root)
        ds[:] = sorted(d for d in ds if not d.startswith(".")
                       and not (rel_dp == "." and d in skip_dirs))
        out += [os.path.normpath(os.path.join(rel_dp, f)) for f in sorted(fs)
                if not f.startswith(".")]
    return out


def vault_files():
    return [r for r in files(SB, EXCLUDE_DIRS) if r not in EXCLUDE]


def unpublished_names():
    """Note names that exist in the vault but are not on the site."""
    excluded = set(EXCLUDE) | {r for r in files(SB) if r.split(os.sep)[0] in EXCLUDE_DIRS}
    return {os.path.basename(r)[:-3] for r in excluded if r.endswith(".md")}


def dest(rel):
    """Public path of a vault file."""
    return RENAME.get(rel, rel)


def drop_empty_sections(text):
    """Remove headings that have nothing under them before the next heading of the same or a
    higher level (used after dropping links, e.g. a Reading section of private lists)."""
    lines = text.split("\n")
    keep = []
    for i, line in enumerate(lines):
        m = re.match(r"(#+) ", line)
        if m:
            rest = (l for l in lines[i + 1:] if l.strip())
            nxt = next(rest, None)
            n = re.match(r"(#+) ", nxt) if nxt is not None else None
            if nxt is None or (n and len(n.group(1)) <= len(m.group(1))):
                continue
        keep.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).rstrip("\n") + "\n"


def make_home(text):
    """The site's home page from Home.md: site title, no "# Home" heading."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"\A\s*# Home[ \t]*\n", "", body)
    return f"---\ntitle: {HOME_TITLE}\n---\n" + body.lstrip("\n")


def make_public(text, unpub):
    """The public version of a vault note."""
    stripped = strip(text)
    if re.sub(r"\s+", "", stripped) != re.sub(r"\s+", "", text):
        text = stripped  # keep strip's blank-line tidy-up only when it removed something
    text = re.sub(r"\[\[Home(#[^\]|]*)?(\|[^\]]*)?\]\]",
                  lambda m: f"[[index{m.group(1) or ''}{m.group(2) or '|Home'}]]", text)

    def name(m):
        return m.group(1).strip().split("/")[-1]

    # a list item that is only a link to an unpublished note: drop the line
    before = text
    text = re.sub(r"(?m)^[ \t]*[-*] \[\[[^\]]*\]\][ \t]*\n?",
                  lambda m: "" if name(LINK.search(m.group(0))) in unpub else m.group(0), text)
    if text != before:
        text = drop_empty_sections(text)
    # other links to unpublished notes: keep the words, drop the link
    return LINK.sub(lambda m: (m.group(3) or name(m)) if name(m) in unpub else m.group(0), text)


def public_version(rel, src, unpub):
    if not rel.endswith(".md"):
        return src
    text = make_public(src, unpub)
    return make_home(text) if rel == "Home.md" else text


def read(root, rel, binary):
    with open(os.path.join(root, rel), "rb" if binary else "r") as f:
        return f.read()


def init():
    unpub = unpublished_names()
    state = {"notes": {}, "hand_edited": []}
    for rel in vault_files():
        if not os.path.exists(os.path.join(WP, dest(rel))):
            continue
        binary = not rel.endswith(".md")
        src, pub = read(SB, rel, binary), read(WP, dest(rel), binary)
        state["notes"][rel] = {"sb": md5(src), "wp": md5(pub)}
        if not binary and public_version(rel, src, unpub).rstrip() != pub.rstrip():
            state["hand_edited"].append(rel)
    save(state)
    print(f"Recorded {len(state['notes'])} published files; "
          f"{len(state['hand_edited'])} public notes are hand-edited (kept unless --force).")


def save(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w") as f:
        json.dump(state, f, indent=1, sort_keys=True, ensure_ascii=False)


def plan(state, force):
    """(action, rel, new_content) for every file that needs attention."""
    unpub = unpublished_names()
    notes, hand = state["notes"], set(state["hand_edited"])
    for rel in vault_files():
        binary = not rel.endswith(".md")
        src = read(SB, rel, binary)
        known = notes.get(rel)
        if known and known["sb"] == md5(src):
            continue
        new = public_version(rel, src, unpub)
        pub = dest(rel)
        if not os.path.exists(os.path.join(WP, pub)):
            yield "ADD", rel, new
        elif known and md5(read(WP, pub, binary)) != known["wp"] and rel not in force:
            yield "PUBLIC CHANGED", rel, None
        elif rel in hand and rel not in force:
            yield "HAND-EDITED", rel, None
        elif read(WP, pub, binary) == new:
            yield "SAME", rel, new  # only the fingerprint needs updating
        else:
            yield "UPDATE", rel, new
    live = set(vault_files())
    for rel in sorted(set(notes) - live):
        if dest(rel) not in PUBLIC_ONLY and os.path.exists(os.path.join(WP, dest(rel))):
            yield "DELETED IN VAULT", rel, None


def main(argv):
    if "--init" in argv:
        return init()
    if not os.path.exists(STATE):
        sys.exit(f"No {STATE}: run  python3 tools/publish.py --init  first.")
    write, delete = "--write" in argv, "--delete" in argv
    force = {argv[i + 1] for i, a in enumerate(argv[:-1]) if a == "--force"}
    with open(STATE) as f:
        state = json.load(f)
    steps = list(plan(state, force))
    if not steps:
        return print("Nothing to publish: wiki_public is up to date with second_brain.")
    for action, rel, new in steps:
        if action != "SAME":
            print(f"{action:17s} {rel}" + (f"  -> {dest(rel)}" if dest(rel) != rel else ""))
        if isinstance(new, str):
            for line in new.splitlines():
                if PERSONAL.search(line):
                    print(f"{'':17s}   CHECK: {line.strip()[:110]}")
    if not write:
        return print("\nDry run: nothing changed. Run again with --write to apply.")
    for action, rel, new in steps:
        dst = os.path.join(WP, dest(rel))
        if action in ("ADD", "UPDATE", "SAME"):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb" if isinstance(new, bytes) else "w") as f:
                f.write(new)
            src = read(SB, rel, isinstance(new, bytes))
            state["notes"][rel] = {"sb": md5(src), "wp": md5(new)}
            if rel in state["hand_edited"]:
                state["hand_edited"].remove(rel)
        elif action == "DELETED IN VAULT" and delete:
            os.remove(dst)
            del state["notes"][rel]
    save(state)
    print("\nWritten. Next: git add wiki_public tools/logs/publish_state.json && "
          'git commit -m "Update wiki" && git push')


if __name__ == "__main__":
    main(sys.argv[1:])
