---
type: project
subject: Projects
---
# SocialWordBook

Index: [[Projects/index|Projects]] · Repository: [github.com/FaridaminAlireza/SocialWordBook](https://github.com/FaridaminAlireza/SocialWordBook)

**WordBook** is a REST API for a shared vocabulary notebook: language learners in a group (for example a class) record new words with a description, examples and tags, and can see the words other group members added. A teacher can follow how students' vocabulary grows. It is built with **Python, FastAPI, SQLAlchemy and PostgreSQL**, with JWT authentication, Alembic migrations, Pytest tests and Docker.

## Key idea

### Features

- Users join groups.
- Add a word with part of speech, description, examples and tags; update or delete it.
- List your own words, or the words of your group, filtered by tag.
- Roles: an **admin** creates users and groups; normal users manage their words and group membership.

### Architecture: model – service – controller

| Layer | Files | Role |
|---|---|---|
| **Controller** (FastAPI router) | `*/api.py` | HTTP endpoints; request and response bodies validated with Pydantic (`*/schemas.py`) |
| **Service** | `*/service.py` | business logic, e.g. creating a word with its tags and examples in one transaction |
| **CRUD** | `*/crud.py` | small database operations used by the services |
| **Model** | `*/models.py` | SQLAlchemy ORM tables |

The code is split by feature, each with the same four files: `word_book/users`, `word_book/groups`, `word_book/words`. `main.py` mounts the three routers on one FastAPI app.

### Data model

```
users ──< users_groups >── groups
  │                           │
  └──< word_keys >────────────┘      (word, part of speech, owner, group, active)
           │
           └──< word_contents >──< word_contents_tags >── tags
                     │
                     └──< word_contents_lists >──< word_contents_lists_items   (examples)
```

A **word key** (the word itself) is separate from its **content** (description, examples, tags), so tags are shared between words and stored once (many-to-many through `word_contents_tags`).

### Endpoints

| Area | Endpoints | Access |
|---|---|---|
| Auth | `POST /token` — log in, get a JWT | anyone |
| Users | `POST`, `GET`, `PUT`, `DELETE /user/` | admin |
| Groups | `POST`, `PUT`, `DELETE /group/`; `GET /group/` | admin; any user for reading |
| Membership | `POST`, `GET`, `DELETE /group/user-group` | logged-in user |
| Words | `POST`, `GET`, `PUT`, `DELETE /word/` | logged-in user |

### Authentication

`POST /token` takes a user name and password (OAuth2 password flow), checks the bcrypt hash, and returns a signed **JWT** (HS256, valid 30 minutes). Every other endpoint gets the current user from the token through FastAPI's `Depends(get_current_user)` or `Depends(admin_required)`.

## Example

```bash
docker compose up --build          # API on http://localhost:8000, Postgres on port 5435
# open http://localhost:8000/docs for the interactive Swagger UI
alembic upgrade head               # create / migrate the tables
pytest                             # tests run against an in-memory SQLite database
```

## Code

```
SocialWordBook/
├── main.py                 FastAPI app, includes the three routers
├── configs/database.py     engine, session, Base, get_db (settings from .env)
├── word_book/
│   ├── users/              api, schemas, crud, models, service/authentication.py (JWT, bcrypt)
│   ├── groups/             api, schemas, crud, models
│   └── words/              api, schemas, crud, models, service
├── alembic/ + alembic.ini  3 migrations (initial schema, table renames, user role column)
├── tests/                  conftest (SQLite in memory, overrides get_db), tests for groups and words
├── Dockerfile, docker-compose.yml
└── requirements.txt, pyproject.toml, pytest.ini
```

## Pitfalls

> [!warning] ⁂ !
> Points found while reading the code:
>
> 1. **JWT secret in the source code.** `SECRET_KEY` is written in `word_book/users/service/authentication.py`, so anyone who reads the public repository can sign valid tokens, admin ones included. Read it from an environment variable instead, and change the value.
> 2. **`.env` is committed.** Its values are empty, so nothing leaks today, but the file is tracked: once real credentials are filled in, they would be pushed. Add `.env` to `.gitignore` and commit a `.env.example` instead.
> 3. **Docker image misses files.** The `Dockerfile` copies only `word_book/` into the image, but the start command is `uvicorn main:app`, and `main.py` and `configs/` live at the top level. It works in `docker compose` only because the project folder is mounted over `/app`. Copy the whole project (`COPY . /app`).
> 4. **Database volume path.** The Postgres volume is mounted at `/var/lib/postgresql/local_data`, but Postgres stores its data in `/var/lib/postgresql/data`, so the data is not kept when the container is recreated. The health check also uses fixed names (`-U postgres -d dictionary`) instead of the `.env` values.
> 5. **First admin.** Creating users requires an admin, so a new installation needs a way to create the first admin (a migration, a seed script, or a command).
> 6. **Missing dependency.** `configs/database.py` imports `python-dotenv`, which is not in `requirements.txt`.
> 7. **Small things.** `create_word` prints and returns `None` when the word exists; an HTTP 409 tells the client what happened. The tests cover groups and words but not users or authentication.

## Related

- [[Network protocols]] — HTTP and HTTPS
- [[Example of Redis RDB and S3]] — another small web architecture
- [[Decorator]], [[Context manager]] — Python features FastAPI relies on (route decorators, `yield` dependencies)
