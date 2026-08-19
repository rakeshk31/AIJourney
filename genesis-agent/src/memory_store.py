import sqlite3
from datetime import datetime


class MemoryStore:

    def __init__(self, db_path="genesis.db"):

        self.db_path = db_path

        self.connection = sqlite3.connect(
            self.db_path
        )

        self._initialize_database()

    # -------------------------------------------------
    # Database initialization
    # -------------------------------------------------

    def _initialize_database(self):

        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                source TEXT,
                created_at TEXT NOT NULL,

                FOREIGN KEY (
                    conversation_id
                )
                REFERENCES conversations(id)
            )
        """)

        self.connection.commit()

    # -------------------------------------------------
    # Create conversation
    # -------------------------------------------------

    def create_conversation(self):

        cursor = self.connection.cursor()

        created_at = datetime.now().isoformat()

        cursor.execute(
            """
            INSERT INTO conversations (created_at)
            VALUES (?)
            """,
            (created_at,)
        )

        self.connection.commit()

        return cursor.lastrowid

    # -------------------------------------------------
    # Save message
    # -------------------------------------------------

    def save_message(
        self,
        conversation_id,
        role,
        content,
        source=None
    ):

        cursor = self.connection.cursor()

        created_at = datetime.now().isoformat()

        cursor.execute(
            """
            INSERT INTO messages (
                conversation_id,
                role,
                content,
                source,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                conversation_id,
                role,
                content,
                source,
                created_at
            )
        )

        self.connection.commit()

    # -------------------------------------------------
    # Load conversation messages
    # -------------------------------------------------

    def load_messages(
        self,
        conversation_id
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT
                role,
                content,
                source
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id ASC
            """,
            (conversation_id,)
        )

        rows = cursor.fetchall()

        messages = []

        for role, content, source in rows:

            message = {
                "role": role,
                "content": content
            }

            if source is not None:
                message["source"] = source

            messages.append(message)

        return messages
# -------------------------------------------------
    # Get latest conversation
    # -------------------------------------------------

    def get_latest_conversation(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT id
            FROM conversations
            ORDER BY id DESC
            LIMIT 1
            """
        )
        row = cursor.fetchone()

        if row is None:
            return None

        return row[0]


    # -------------------------------------------------
    # Close database connection
    # -------------------------------------------------

    def close(self):

        self.connection.close()