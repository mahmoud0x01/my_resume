"""Compare two SQLite backups while the source connection stays open. Python 3.8+."""
from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
from tempfile import TemporaryDirectory


def inspect_backup(path):
    with closing(sqlite3.connect(path)) as restored:
        integrity = restored.execute("PRAGMA quick_check").fetchone()[0]
        tickets = restored.execute("SELECT id FROM tickets ORDER BY id").fetchall()
    return integrity, [row[0] for row in tickets]


def main():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "service.db"
        file_copy = root / "file-copy.db"
        snapshot = root / "online-backup.db"
        with closing(sqlite3.connect(source)) as db:
            mode = db.execute("PRAGMA journal_mode=WAL").fetchone()[0]
            assert mode == "wal", mode
            db.execute("PRAGMA wal_autocheckpoint=0")
            db.execute("CREATE TABLE tickets (id INTEGER PRIMARY KEY)")
            db.execute("INSERT INTO tickets VALUES (101)")
            db.commit()
            checkpoint = db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
            assert checkpoint == (0, 0, 0), checkpoint

            db.execute("INSERT INTO tickets VALUES (102)")
            db.commit()
            shutil.copyfile(source, file_copy)
            with closing(sqlite3.connect(snapshot)) as dest:
                db.backup(dest)

        print("SQLite", sqlite3.sqlite_version)
        for label, path, expected in [
            ("file copy", file_copy, [101]),
            ("online backup", snapshot, [101, 102]),
        ]:
            integrity, tickets = inspect_backup(path)
            print(f"{label}: quick_check={integrity}, tickets={tickets}")
            assert (integrity, tickets) == ("ok", expected)


if __name__ == "__main__":
    main()
