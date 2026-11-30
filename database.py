import os
import sqlite3

DB_NAME = "college.db"

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    DB_NAME
)


def getConnection():

    return sqlite3.connect(DB_PATH)


def createTables():

    conn = getConnection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        roll INTEGER PRIMARY KEY,
        name TEXT,
        course TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        roll INTEGER,
        date TEXT,
        status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS marks(
        roll INTEGER,
        python INTEGER,
        dbms INTEGER,
        java INTEGER,
        maths INTEGER
    )
    """)

    conn.commit()

    conn.close()
