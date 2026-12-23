---
type: todo
---
# To do list

Private — the `To do` folder is never published (excluded in `tools/publish.py`).

Goal: be ready to start applying on **Mon 4 January 2027**. Tick items off as you go (click the box in Obsidian).

## 1. This week — repository and vault housekeeping (≈ 30 min)

- [ ] Stop tracking the backups: `git rm --cached tools/logs/*.tgz` (in `~/Development/MindVault`)
- [ ] Record the current public state: `python3 tools/publish.py --init`
- [ ] Commit and push; check the site rebuilds (GitHub → Actions)
- [ ] Check GitHub → MindVault → Settings: is the repository public? If yes, decide whether `second_brain` (interview notes, thesis notes) should be on GitHub
- [x] Removed the duplicate arc-length section (Arc length now links to Polar coordinates)
- [x] Deleted the empty notes *Rotation formula (code)* and *Integration by substitution (code)*
- [ ] Decide on the "remove me" paragraph in *Least squares conformal maps (LSCM)*
- [x] Move misplaced notes: 10 single moves and a new *Numerical methods* subject (done 22 Dec)
- [ ] Optional: a *Fourier analysis* subject, and the judgement calls (Binary search, Subarray with max sum, Linearity definition, Histogram moments)

## 2. Before 4 January — projects (≈ 2 days)

### SocialWordBook (highest priority, ≈ ½ day)

- [ ] Move the JWT `SECRET_KEY` out of `authentication.py` into an environment variable, and change its value
- [ ] Stop tracking `.env`; add it to `.gitignore`; commit a `.env.example`
- [ ] Dockerfile: copy the whole project (`main.py` and `configs/` are missing from the image)
- [ ] docker-compose: Postgres volume → `/var/lib/postgresql/data`; health check from `.env` values
- [ ] Add a way to create the first admin (seed script or migration)
- [ ] Add `python-dotenv` to `requirements.txt`
- [ ] Return HTTP 409 when a word already exists
- [ ] Add tests for users and login
- [ ] GitHub Actions: run `pytest` on every push; add the badge to the README
- [ ] README: a short `curl` / Swagger example

### CSVQuery (≈ ½ day)

- [ ] Fix the binary cache: write each field as length + bytes (not raw `std::string`)
- [ ] Fix the memory leaks (`new Record`, `new …Algorithm`)
- [ ] Check column names before using `member_mapper` (crash on unknown column)
- [ ] Make the hash index non-negative (`unsigned char`, unsigned result)
- [ ] Merge sort: merge into a buffer (no erase/insert), use `<=` for stability
- [ ] Fix `run.sh` (`cd build/ make` → `cmake --build build`)
- [ ] GitHub Actions: build and run the GoogleTest tests; badge
- [ ] README: replace "my first work in C++" with what it shows; optional timing table vs `std::sort` / `std::unordered_map`
- [ ] Optional: terminal recording (asciinema or GIF) of a session

### ImageColorMorph (≈ 2–3 h)

- [ ] Fix the pixel type in `create_frames` (`Vec3f` on 8-bit images → `Vec3b`)
- [ ] Fix the frame condition (misplaced brackets)
- [ ] Remove the duplicate colour (Light Gray = Silver); rename the CMake project
- [ ] Put a GIF of a morph at the top of the README
- [ ] Note the performance idea under "Future work"

### Stork GPS project (presenting only, no new analysis)

- [ ] Static results page (GitHub Pages): tracks on a map, behaviour states, sampling-interval findings
- [ ] Clear README entry point to the results

### GitHub profile

- [ ] Pin: stork project, SocialWordBook, CSVQuery, ImageColorMorph
- [ ] Each project: clean, separate commits for the fixes (not one big upload)

## 3. Applications (from 4 January)

- [ ] CV "Selected projects": stork project + SocialWordBook (+ one C++ project depending on the role)
- [ ] One-line description per project, matched to the job type (research / data vs software)
- [ ] Optional, if time: deploy SocialWordBook with a demo account and read-only sample data

## 4. Notes — corrections (30–45 min a day, until 4 January, then stop)

All 51 checked problems were reviewed and fixed on 23 Dec; no `⁂ !` boxes are left in the notes (only in the three project notes, which are about the repositories).

- [x] The 7 code bugs (plus *Largest rectangle in histogram*: both versions were wrong, replaced)
- [x] Maths errors and slips in all notes
- [x] Wording issues
- [x] Merged/removed the clear repeats (23 Dec)

## Later

- [ ] Move the stork theory notes to the `animal_tracking` repo and the project notes to their own repos (or a projects repo); then remove `Projects/` (it now holds the stork notes too) from the vault, the stork `fig*` images, `theory_sync.py`, and turn the ~25 "used in" links from concept notes into links to the repos
- [ ] Stork notes: apply the Key idea / Example / … structure in `docs/theory`, then run `tools/theory_sync.py`
- [ ] Tags (topics) — when you are ready to add them
- [ ] Quartz Explorer: let a folder click open its index page (`folderClickBehavior: link`)
