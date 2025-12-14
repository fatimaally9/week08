import sqlite3
from pathlib import Path

DB_PATH = Path("DATA") / "intelligence_platform.db"

def connect_database(db_path=DB_PATH):
    """Connect to SQLite database, ensuring folder exists."""
    # Make sure the parent directory exists
    db_path.parent.mkdir(parents=True, exist_ok=True)
    
    return sqlite3.connect(str(db_path))