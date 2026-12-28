"""SQLite access, schema and the atomic transaction helper."""
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def connect(path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path), timeout=20, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA synchronous=NORMAL")
    return conn


@contextmanager
def tx(conn):
    """Serialised write transaction: everything inside commits, or nothing does."""
    conn.execute("BEGIN IMMEDIATE")
    try:
        yield conn
    except BaseException:
        conn.execute("ROLLBACK")
        raise
    conn.execute("COMMIT")


def one(conn, sql, *args):
    row = conn.execute(sql, args).fetchone()
    return dict(row) if row else None


def rows(conn, sql, *args):
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def scalar(conn, sql, *args):
    row = conn.execute(sql, args).fetchone()
    return row[0] if row else None


def init(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = connect(path)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript(SCHEMA)
    conn.execute(f"PRAGMA user_version={SCHEMA_VERSION}")
    from .seed import seed
    with tx(conn):
        seed(conn)
    conn.close()


SCHEMA = """
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT NOT NULL, updated_at TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS uploads(
  id TEXT PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN('profile','evidence','cover','team')),
  filename TEXT NOT NULL, mime TEXT NOT NULL, size INTEGER NOT NULL, sha256 TEXT NOT NULL,
  member_id INTEGER, admin_id INTEGER, created_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_uploads_sha ON uploads(sha256);

CREATE TABLE IF NOT EXISTS members(
  id INTEGER PRIMARY KEY, full_name TEXT NOT NULL, email TEXT NOT NULL COLLATE NOCASE UNIQUE,
  password_hash TEXT NOT NULL, department TEXT NOT NULL, academic_year TEXT NOT NULL,
  usn TEXT COLLATE NOCASE UNIQUE, phone TEXT NOT NULL DEFAULT '', photo_id TEXT REFERENCES uploads(id),
  referral_code TEXT NOT NULL UNIQUE, referred_by INTEGER REFERENCES members(id),
  state TEXT NOT NULL DEFAULT 'applicant' CHECK(state IN('applicant','active','suspended')),
  email_consent INTEGER NOT NULL DEFAULT 0, best_rank INTEGER, approved_at TEXT, created_at TEXT NOT NULL,
  CHECK(referred_by IS NULL OR referred_by<>id));
CREATE INDEX IF NOT EXISTS ix_members_state ON members(state, full_name);

CREATE TABLE IF NOT EXISTS aws_identities(
  member_id INTEGER PRIMARY KEY REFERENCES members(id) ON DELETE CASCADE,
  alias TEXT NOT NULL COLLATE NOCASE UNIQUE, email TEXT NOT NULL COLLATE NOCASE UNIQUE,
  verified_by INTEGER REFERENCES admins(id), verified_at TEXT);

CREATE TABLE IF NOT EXISTS applications(
  id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL UNIQUE REFERENCES members(id) ON DELETE CASCADE,
  reference TEXT NOT NULL UNIQUE, flow TEXT NOT NULL CHECK(flow IN('new','existing')),
  status TEXT NOT NULL DEFAULT 'Pending' CHECK(status IN('Pending','Approved','Rejected','More Information Required')),
  applicant_message TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_app_status ON applications(status, created_at);
CREATE TABLE IF NOT EXISTS application_events(
  id INTEGER PRIMARY KEY, application_id INTEGER NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
  action TEXT NOT NULL, message TEXT NOT NULL DEFAULT '', internal_note TEXT NOT NULL DEFAULT '',
  actor TEXT NOT NULL, created_at TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS membership_cards(
  member_id INTEGER PRIMARY KEY REFERENCES members(id) ON DELETE CASCADE,
  membership_id TEXT NOT NULL UNIQUE, token TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL DEFAULT 'Active' CHECK(status IN('Active','Revoked')),
  issued_at TEXT NOT NULL, reissued_at TEXT);

CREATE TABLE IF NOT EXISTS roles(name TEXT PRIMARY KEY, label TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS role_permissions(
  role TEXT NOT NULL REFERENCES roles(name), permission TEXT NOT NULL, PRIMARY KEY(role, permission));
CREATE TABLE IF NOT EXISTS admins(
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL COLLATE NOCASE UNIQUE,
  password_hash TEXT NOT NULL, role TEXT NOT NULL REFERENCES roles(name),
  is_active INTEGER NOT NULL DEFAULT 1, must_change_password INTEGER NOT NULL DEFAULT 1,
  totp_secret TEXT, totp_enabled INTEGER NOT NULL DEFAULT 0, totp_last_step INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL);
CREATE UNIQUE INDEX IF NOT EXISTS ux_one_super ON admins(role) WHERE role='super_admin';
CREATE TABLE IF NOT EXISTS admin_permissions(
  admin_id INTEGER NOT NULL REFERENCES admins(id) ON DELETE CASCADE, permission TEXT NOT NULL,
  allowed INTEGER NOT NULL, PRIMARY KEY(admin_id, permission));
CREATE TABLE IF NOT EXISTS sessions(
  token_hash TEXT PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN('member','admin')), user_id INTEGER NOT NULL,
  expires_at REAL NOT NULL, created_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_sessions_user ON sessions(kind, user_id);
CREATE TABLE IF NOT EXISTS audit_logs(
  id INTEGER PRIMARY KEY, actor TEXT NOT NULL, action TEXT NOT NULL, target TEXT NOT NULL DEFAULT '',
  details TEXT NOT NULL DEFAULT '', ip TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS social_accounts(
  platform TEXT PRIMARY KEY, handle TEXT NOT NULL, url TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS campaigns(
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, description TEXT NOT NULL DEFAULT '',
  platform TEXT NOT NULL DEFAULT 'Any', starts_on TEXT, ends_on TEXT,
  is_active INTEGER NOT NULL DEFAULT 1, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS content_calendar(
  id INTEGER PRIMARY KEY, date TEXT NOT NULL, topic TEXT NOT NULL, platform TEXT NOT NULL, post_format TEXT NOT NULL,
  caption TEXT NOT NULL DEFAULT '', hashtags TEXT NOT NULL DEFAULT '', creative TEXT NOT NULL DEFAULT '',
  cta TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'Planned' CHECK(status IN('Planned','Ready','Published','Skipped')));

CREATE TABLE IF NOT EXISTS activities(
  id INTEGER PRIMARY KEY, key TEXT UNIQUE, title TEXT NOT NULL, category TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '', instructions TEXT NOT NULL DEFAULT '', points INTEGER NOT NULL CHECK(points BETWEEN 0 AND 10000),
  variable_points INTEGER NOT NULL DEFAULT 0, verification TEXT NOT NULL DEFAULT 'proof' CHECK(verification IN('proof','event','referral')),
  proof_requirement TEXT NOT NULL DEFAULT '', approval_rules TEXT NOT NULL DEFAULT '', starts_on TEXT, ends_on TEXT,
  max_submissions INTEGER NOT NULL DEFAULT 1 CHECK(max_submissions>0), min_points INTEGER NOT NULL DEFAULT 0,
  eligible_years TEXT NOT NULL DEFAULT '', needs_studio INTEGER NOT NULL DEFAULT 0,
  is_active INTEGER NOT NULL DEFAULT 1, is_deleted INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS submissions(
  id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  activity_id INTEGER NOT NULL REFERENCES activities(id), platform TEXT NOT NULL DEFAULT '',
  campaign_id INTEGER REFERENCES campaigns(id), template_key TEXT NOT NULL DEFAULT '', creation_id INTEGER,
  proof_url TEXT NOT NULL DEFAULT '', evidence_id TEXT REFERENCES uploads(id), notes TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'Pending Review' CHECK(status IN('Pending Review','Approved','Rejected','Resubmission Required')),
  points INTEGER NOT NULL DEFAULT 0, feedback TEXT NOT NULL DEFAULT '', reviewed_by TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL, reviewed_at TEXT);
CREATE INDEX IF NOT EXISTS ix_sub_queue ON submissions(status, created_at);
CREATE INDEX IF NOT EXISTS ix_sub_member ON submissions(member_id, activity_id, status);
CREATE UNIQUE INDEX IF NOT EXISTS ux_sub_campaign ON submissions(member_id, activity_id, campaign_id)
  WHERE campaign_id IS NOT NULL AND status IN('Pending Review','Approved','Resubmission Required');
CREATE UNIQUE INDEX IF NOT EXISTS ux_sub_url ON submissions(activity_id, proof_url)
  WHERE proof_url<>'' AND status IN('Pending Review','Approved');

CREATE TABLE IF NOT EXISTS points_transactions(
  id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  category TEXT NOT NULL, points INTEGER NOT NULL, description TEXT NOT NULL, source TEXT NOT NULL, source_id INTEGER NOT NULL,
  created_by TEXT NOT NULL, created_at TEXT NOT NULL, UNIQUE(source, source_id, member_id));
CREATE INDEX IF NOT EXISTS ix_pts_member ON points_transactions(member_id, category, points);
CREATE INDEX IF NOT EXISTS ix_pts_time ON points_transactions(created_at, member_id, points);
CREATE VIEW IF NOT EXISTS leaderboard_data AS
  SELECT m.id member_id, COALESCE(SUM(p.points),0) total, MAX(p.created_at) reached_at
  FROM members m LEFT JOIN points_transactions p ON p.member_id=m.id WHERE m.state='active' GROUP BY m.id;

CREATE TABLE IF NOT EXISTS referrals(
  id INTEGER PRIMARY KEY, referrer_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  referred_id INTEGER NOT NULL UNIQUE REFERENCES members(id) ON DELETE CASCADE,
  status TEXT NOT NULL DEFAULT 'Pending' CHECK(status IN('Pending','Successful','Rejected')),
  created_at TEXT NOT NULL, credited_at TEXT, CHECK(referrer_id<>referred_id));
CREATE INDEX IF NOT EXISTS ix_ref ON referrals(referrer_id, status);

CREATE TABLE IF NOT EXISTS achievements(
  key TEXT PRIMARY KEY, name TEXT NOT NULL, description TEXT NOT NULL, metric TEXT NOT NULL, threshold INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS member_achievements(
  member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE, key TEXT NOT NULL REFERENCES achievements(key),
  created_at TEXT NOT NULL, PRIMARY KEY(member_id, key));

CREATE TABLE IF NOT EXISTS rewards(
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, category TEXT NOT NULL, description TEXT NOT NULL DEFAULT '',
  points_required INTEGER NOT NULL CHECK(points_required>=0), eligible_years TEXT NOT NULL DEFAULT '',
  quantity INTEGER NOT NULL CHECK(quantity>=0), is_active INTEGER NOT NULL DEFAULT 1, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS reward_claims(
  id INTEGER PRIMARY KEY, reward_id INTEGER NOT NULL REFERENCES rewards(id), member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  status TEXT NOT NULL DEFAULT 'Pending' CHECK(status IN('Pending','Approved','Distributed','Rejected')),
  note TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE UNIQUE INDEX IF NOT EXISTS ux_claim ON reward_claims(reward_id, member_id) WHERE status<>'Rejected';

CREATE TABLE IF NOT EXISTS events(
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, type TEXT NOT NULL, description TEXT NOT NULL DEFAULT '',
  starts_at TEXT NOT NULL, ends_at TEXT NOT NULL, venue TEXT NOT NULL, meeting_link TEXT NOT NULL DEFAULT '',
  registration_info TEXT NOT NULL DEFAULT '', capacity INTEGER CHECK(capacity IS NULL OR capacity>0),
  points INTEGER NOT NULL DEFAULT 50 CHECK(points BETWEEN 0 AND 10000), cover_id TEXT REFERENCES uploads(id), checkin_token TEXT NOT NULL UNIQUE,
  checkin_open INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL DEFAULT 'Published' CHECK(status IN('Draft','Published','Cancelled')),
  created_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_events_time ON events(status, starts_at);
CREATE TABLE IF NOT EXISTS event_registrations(
  event_id INTEGER NOT NULL REFERENCES events(id) ON DELETE CASCADE, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  created_at TEXT NOT NULL, PRIMARY KEY(event_id, member_id));
CREATE TABLE IF NOT EXISTS attendance(
  event_id INTEGER NOT NULL REFERENCES events(id) ON DELETE CASCADE, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  method TEXT NOT NULL CHECK(method IN('qr','admin')), verified_by TEXT NOT NULL, created_at TEXT NOT NULL, PRIMARY KEY(event_id, member_id));

CREATE TABLE IF NOT EXISTS announcements(
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, content TEXT NOT NULL, category TEXT NOT NULL DEFAULT 'General',
  pinned INTEGER NOT NULL DEFAULT 0, published_by TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS notifications(
  id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE, title TEXT NOT NULL,
  message TEXT NOT NULL, link TEXT NOT NULL DEFAULT '', is_read INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_notif ON notifications(member_id, is_read, id);

CREATE TABLE IF NOT EXISTS studio_templates(
  key TEXT PRIMARY KEY, name TEXT NOT NULL, kicker TEXT NOT NULL, headline TEXT NOT NULL, subline TEXT NOT NULL,
  background TEXT NOT NULL, accent TEXT NOT NULL, requires TEXT NOT NULL DEFAULT '', sort INTEGER NOT NULL, is_active INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS studio_creations(
  id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE, template_key TEXT NOT NULL,
  platform TEXT NOT NULL, format TEXT NOT NULL, background TEXT NOT NULL, caption TEXT NOT NULL DEFAULT '',
  output TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_creations ON studio_creations(member_id, id);

CREATE TABLE IF NOT EXISTS team_members(
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, designation TEXT NOT NULL, badge TEXT NOT NULL DEFAULT '', intro TEXT NOT NULL DEFAULT '',
  responsibilities TEXT NOT NULL DEFAULT '', photo TEXT NOT NULL DEFAULT '', linkedin TEXT NOT NULL DEFAULT '',
  instagram TEXT NOT NULL DEFAULT '', github TEXT NOT NULL DEFAULT '', sort INTEGER NOT NULL DEFAULT 0, is_active INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS contact_messages(
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL, topic TEXT NOT NULL, message TEXT NOT NULL,
  handled INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL);
"""
