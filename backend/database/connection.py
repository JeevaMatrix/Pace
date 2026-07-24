"""
==========================================================
File : connection.py

Purpose:
Provides a centralized SQLite database connection
for the entire PACE application.

Author : Jeevanandh R
Project : PACE
==========================================================

Threading note (2026): FastAPI runs synchronous `def` route handlers
(which is most of them in this app) across a pool of worker threads,
not on a single thread. The previous version kept exactly ONE shared
sqlite3.Connection object as a class-level singleton — check_same_thread
=False silences Python's own safety check for that, but doesn't make
concurrent access from multiple threads actually safe; sqlite3's docs
are explicit that sharing one connection across threads without your
own locking is asking for trouble under real concurrent load (locked-
database errors, or worse). Switched to one connection PER THREAD via
threading.local() — every worker thread gets its own connection to the
same file, which is the standard safe pattern for SQLite + a threaded
web server, and requires no changes anywhere else since get_connection()
still returns "the" connection from the caller's point of view.
"""

import sqlite3
import threading
from pathlib import Path


DATABASE_NAME = "pace.db"

DATABASE_PATH = Path(__file__).parent / DATABASE_NAME


class DatabaseConnection:

    """
    Per-thread SQLite connection, one per thread, all pointed at the
    same file.
    """

    _local = threading.local()

    @classmethod
    def get_connection(cls):

        connection = getattr(cls._local, "connection", None)

        if connection is None:

            connection = sqlite3.connect(

                DATABASE_PATH,

                check_same_thread=False,
                timeout=30.0

            )

            connection.row_factory = sqlite3.Row
            
            # Enable WAL mode for better concurrent access
            try:
                connection.execute("PRAGMA journal_mode=WAL")
                connection.execute("PRAGMA busy_timeout=30000")
            except Exception as e:
                print(f"Warning: Could not set PRAGMA settings: {e}")

            cls._local.connection = connection

        return connection
