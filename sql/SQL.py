import sqlite3

conn = sqlite3.connect('example.db')
with sqlite3.connect('example.db') as conn:

    cursor = conn.cursor()
    cursor.execute('PRAGMA foreign_keys = ON;')
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            age INTEGER, 
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS post (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            user_id INTEGER  NOT NULL,
            title TEXT NOT NULL,
            content TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    ''')

conn.commit()

import sqlite3
from datetime import datetime
from typing import List, Dict, Optional

class BlogDB:
    def __init__(self, db_name: str = 'blog.db'):
        self. db_name = db_name
        self.init_db

    def init_db(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.execute('PRAGMA foreign_keys = ON')
            conn. execute('''
                CREATE TABLE IF NOT EXISTS users ( 
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    username TEXT UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    user_id INTEGER NOT NULL, 
                    title TEXT NOT NULL, 
                    content TEXT NOT NULL, 
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                 )
            ''')

    def create_user (self, username: str) -> int:
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute (
                "INSERT INTO users (username) VALUES (?)",

                (username,)
            )
            return cursor.lastrowid

    def create_post (self, user_id: int, title: str, content: str) -> int:
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                    "INSERT INTO posts (user_id, title, content) VALUES (?, ?, ?)",
                          (user_id, title, content)
            )
            return cursor.lastrowid

    def get_user(self, username: str) -> List[Dict]:
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursot()
            cursor.execute('''
            SELECT posts.title, posts.content, posts.created_at
            FROM posts
            JOIN users ON posts.user_id = users.id
            WHERE users.username = ?
            ORDER BY created_at DESC 
            ''', (username))
            return [dict(row) for row in cursor.fetchall()]

if __name__ == '__main__':
    db = BlogDB()

