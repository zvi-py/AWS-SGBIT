# Backup and recovery

- Back up now: `python manage.py backup`. This is safe while the site is running. The file includes the database and all uploaded images.
- Every day: set `AUTO_BACKUP=1`.
- Backups contain private student data. Store a copy on another machine, in a place only the Super Admin can open.

## Restore

1. Stop the server.
2. `python manage.py restore backups/club-<date>.zip`
3. Start the server and check `/healthz` and the leaderboard.

The backup is checked before anything changes. Your previous data folder is kept beside the new one as `data.before-restore-<date>`. Delete it once you are sure.
