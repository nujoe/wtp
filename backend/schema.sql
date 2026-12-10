BEGIN IMMEDIATE;
CREATE TABLE works (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    year TEXT NOT NULL DEFAULT '',
    description TEXT NOT NULL DEFAULT '',
    sort_order INTEGER NOT NULL DEFAULT 0,
    version INTEGER NOT NULL DEFAULT 1,
    updated_at TEXT NOT NULL
);
CREATE TABLE assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    relative_path TEXT NOT NULL UNIQUE,
    media_type TEXT NOT NULL,
    width INTEGER,
    height INTEGER,
    checksum TEXT NOT NULL,
    format_mismatch INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE blocks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    work_id INTEGER NOT NULL REFERENCES works(id),
    kind TEXT NOT NULL CHECK(kind IN ('text', 'image', 'video')),
    text TEXT NOT NULL DEFAULT '',
    asset_id INTEGER REFERENCES assets(id),
    caption TEXT NOT NULL DEFAULT '',
    alt_text TEXT NOT NULL DEFAULT '',
    print_asset_id INTEGER REFERENCES assets(id),
    sort_order INTEGER NOT NULL
);
CREATE INDEX blocks_work_order ON blocks(work_id, sort_order);
PRAGMA user_version = 1;
COMMIT;
