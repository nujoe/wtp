# Base backend implementation plan

> Execute with superpowers:executing-plans in this session. Existing user authorization covers implementation; no additional approval step.

**Goal:** Local portfolio storage and a minimal usable Jinja editor.
**Architecture:** One Flask app, SQLite, files in assets; no ORM or additional runtime packages.
**Tech Stack:** Existing Flask/Jinja, sqlite3, vanilla JS, unittest.
**Spec:** `docs/backend-design.md`, plus the user's permission for basic HTML controls.

## Constraints and decisions
- Preserve existing index.html, CSS, main.js, assets and manifests. Add /editor separately.
- Use .venv/bin/python. No home-level Git operations, commits, push or dependency installation.
- PDF, imposition, public authentication and uploads remain outside this base.
- Local-only editing checks loopback peer + trusted host + same origin + session CSRF. No proxy trust.
- Unknown image/video dimensions remain null; use actual file MIME for format mismatch reporting.
- Only local code/docs are changed; GitHub destination remains nujoe/wtp.

## Review focus
1. Stale updates and malformed blocks must leave the entire existing work intact.
2. Reimport and repeated init must preserve identifiers and existing content.
3. Files outside assets, including symlinks, must not be served or indexed.
4. Nonlocal/cross-origin writes and missing CSRF must be rejected.
5. Jinja editor must preserve plain text, block ordering and unresolved conflicts.

## Tasks
- [x] Write behavioral tests in tests/test_backend.py; run unittest and observe missing app factory failure.
- [x] Implement app.create_app(config), backend/db.py + schema.sql, backend/content.py, backend/assets.py, backend/routes.py and backend/security.py. CLI init-db/import-assets are additive. GET works/assets; POST/PUT editor works use a single transaction and version comparison.
- [x] Run tests: create/read/update, rollback, duplicate slug, foreign asset/block rejection, reimport, safe paths, authorization, non-destructive migrations.
- [x] Add templates/editor.html, templates/_block_fields.html and static/js/editor.js. Native form elements only; Jinja populates saved content and asset choices. Save/create/reorder/remove blocks with fetch API and CSRF.
- [x] Initialize the real local DB; import actual assets; verify counts, mismatched files and preserved UI hashes. Browser-check create/edit/reload using temporary test data, not the user's DB.
- [x] Review the implementation, document commands/contracts and update CURRENT.md with actual results and limits.

## Execution record
- Planning: user approved base design; later authorized minimal Jinja controls. Existing homepage remains untouched.

- Verification: 12 unittest cases passed; real DB registered 169 media assets, no user works seeded. Existing UI SHA-256 values unchanged. Local HTTP routes returned 200 and SQLite integrity_check returned ok.
- Final review: independent read-only reviewer found save-in-flight edits and leading textarea newline loss. Both were reproduced in browser, fixed, and verified: all controls disabled during delayed saves; leading newlines in description/text/caption survive reload. No deferred review findings.
- Scope preserved: remote authentication, uploads, final shared-layout CMS, PDF/imposition remain future work. No Git operations.
- Environment: cloud-backed source files may need longer to read; file probing timeout raised to 120 seconds after a real reimport timed out. Failed scan commits no partial changes.
