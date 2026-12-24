-- Only the production Worker appends releases. No account data in public assets.
CREATE TABLE IF NOT EXISTS deployments (
  seq INTEGER PRIMARY KEY,
  id TEXT NOT NULL UNIQUE,
  parent TEXT NOT NULL UNIQUE,
  revision TEXT NOT NULL,
  tiles TEXT NOT NULL,
  verified_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS model_versions (
  model TEXT NOT NULL,
  version INTEGER NOT NULL,
  deployment TEXT NOT NULL REFERENCES deployments(id),
  fingerprint TEXT,
  action TEXT NOT NULL CHECK(action IN ('baseline','created','updated','removed','restored')),
  PRIMARY KEY(model, version),
  UNIQUE(model, deployment)
);
CREATE TABLE IF NOT EXISTS contributors (
  identity TEXT PRIMARY KEY NOT NULL,
  public_id TEXT NOT NULL UNIQUE DEFAULT ('ctr_' || lower(hex(randomblob(16)))),
  account_id TEXT
);
CREATE TABLE IF NOT EXISTS version_authors (
  model TEXT NOT NULL,
  version INTEGER NOT NULL,
  identity TEXT REFERENCES contributors(identity),
  pr INTEGER,
  source_commit TEXT NOT NULL,
  evidence TEXT NOT NULL,
  provider TEXT,
  agent_model TEXT,
  reasoning_level TEXT,
  FOREIGN KEY(model, version) REFERENCES model_versions(model,version)
);
CREATE INDEX IF NOT EXISTS by_version ON version_authors(model,version);

-- Corrections supersede the displayed credits. Original evidence stays intact.
CREATE TABLE IF NOT EXISTS credit_edits (
  id INTEGER PRIMARY KEY,
  model TEXT NOT NULL,
  version INTEGER,
  pr INTEGER,
  editor INTEGER NOT NULL CHECK(editor=1890341),
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  reason TEXT NOT NULL,
  authors TEXT NOT NULL CHECK(json_valid(authors) AND json_type(authors)='array'),
  CHECK((version IS NULL) <> (pr IS NULL)),
  FOREIGN KEY(model,version) REFERENCES model_versions(model,version)
);
CREATE INDEX IF NOT EXISTS edits_by_version ON credit_edits(model,version,id);
CREATE INDEX IF NOT EXISTS edits_by_pr ON credit_edits(model,pr,id);

CREATE TRIGGER IF NOT EXISTS edit_contributors AFTER INSERT ON credit_edits
BEGIN
  INSERT OR IGNORE INTO contributors(identity)
    SELECT json_extract(value,'$.identity') FROM json_each(NEW.authors);
END;
