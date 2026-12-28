# Setup

You need Python 3.11 or newer.

```
python -m venv .venv
.venv\Scripts\activate          (Windows)      source .venv/bin/activate   (Mac, Linux)
pip install -r requirements.txt
python manage.py create-admin --name "Full Name" --email you@example.com --super
python manage.py create-admin --name "Full Name" --email ops@example.com
python serve.py
```

Open http://127.0.0.1:8080. Administrators sign in at `/admin`.

- Each `create-admin` command prints a one-time password. It must be changed at the first sign-in.
- There is one Super Admin. All other administrators are Operational Admins. The Super Admin can change their permissions in Admin > Administrators.
- Turn on two-step sign-in in Admin > My security.
- Lost access: `python manage.py reset-admin --email you@example.com`.
- Members who forget their password ask the Super Admin (Members > Manage > Reset password).

No members, points, events or statistics are included. Everything shown on the site comes from the database in `data/`.

## Where things are

| Path | Contents |
| --- | --- |
| `index.html`, `_next/`, `teams-archive/` | Original homepage and team page |
| `club/` | Server: `public.py`, `member.py`, `admin.py`, `points.py`, `security.py`, `db.py` |
| `club/seed.py` | Starting activities, points, templates and calendar from README.md |
| `club/static/` | Pages, styles, studio and card drawing |
| `data/` | Database and uploads. Private, never commit it |

`club/seed.py` is only used the first time. Later changes are made in Admin.
