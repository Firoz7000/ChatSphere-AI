import sqlite3
import os

from config import DATABASE_PATH


def get_connection():

    os.makedirs(
        os.path.dirname(DATABASE_PATH) or ".",
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT DEFAULT 'New Chat',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(conversation_id)
            REFERENCES conversations(id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


def create_conversation():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO conversations (title)
        VALUES ('New Chat')
    """)

    conversation_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return conversation_id


def get_conversations():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM conversations
        ORDER BY updated_at DESC
    """)

    conversations = [
        dict(row) for row in cursor.fetchall()
    ]

    connection.close()

    return conversations


def save_message(conversation_id, role, content):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO messages
        (conversation_id, role, content)
        VALUES (?, ?, ?)
    """, (conversation_id, role, content))

    if role == "user":

        cursor.execute("""
            SELECT COUNT(*) FROM messages
            WHERE conversation_id = ?
        """, (conversation_id,))

        count = cursor.fetchone()[0]

        if count == 1:
            title = content[:40]

            cursor.execute("""
                UPDATE conversations
                SET title = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (title, conversation_id))

    cursor.execute("""
        UPDATE conversations
        SET updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (conversation_id,))

    connection.commit()
    connection.close()


def get_messages(conversation_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE conversation_id = ?
        ORDER BY id ASC
    """, (conversation_id,))

    messages = [
        dict(row) for row in cursor.fetchall()
    ]

    connection.close()

    return messages


def delete_conversation(conversation_id):

    connection = get_connection()

    connection.execute("PRAGMA foreign_keys = ON")

    connection.execute("""
        DELETE FROM conversations
        WHERE id = ?
    """, (conversation_id,))

    connection.commit()
    connection.close()