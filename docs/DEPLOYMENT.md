# Deployment

The platform needs a server that runs Python and keeps files on disk. Static hosting such as GitHub Pages can only show the homepage: sign-up, login, points and the admin panel will not work there.

Run one copy of the app: `python serve.py`. Rate limits and short caches are kept in memory, and the database is a SQLite file, so do not start several copies or put `data/` on a network drive.

Put it behind HTTPS (for example Caddy):

```
club.example.org {
    reverse_proxy 127.0.0.1:8080
}
```

## Environment variables

| Name | Purpose |
| --- | --- |
| `BASE_URL` | Public address, such as `https://club.example.org`. Used in QR codes and referral links. **Set this** |
| `SECURE_COOKIES=1` | **Required with HTTPS** |
| `TRUST_PROXY=1` | Set only when behind your own reverse proxy |
| `HOST`, `PORT` | Default `127.0.0.1` and `8080` |
| `DATA_DIR` | Database and uploads. Default `data/` |
| `AUTO_BACKUP=1`, `BACKUP_DIR`, `BACKUP_KEEP` | Daily backup, its folder, and how many to keep (14) |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` | Email notifications, sent only to members who agreed. Without these, notifications appear only on the site |
| `FFMPEG` | Path to ffmpeg. Needed only for browsers that cannot record MP4 themselves |

Keep passwords in environment variables, never in the repository.

## Before opening registrations

1. Set `BASE_URL` first. QR codes made earlier point to the old address.
2. Create the administrators and turn on two-step sign-in.
3. Check the email, address, social links and AWS invitation in Admin > Settings.
4. Turn on backups and practise one restore.
5. Submit one test application over the public address, then reject it.

`GET /healthz` returns 200 while the app and database work.
