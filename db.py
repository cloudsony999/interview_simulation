import sqlite3

def create_db():

    conn = sqlite3.connect("interview.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interview(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        answer TEXT,
        score INTEGER,
        feedback TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_result(question, answer, score, feedback):

    conn = sqlite3.connect("interview.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO interview
    (question,answer,score,feedback)
    VALUES(?,?,?,?)
    """,
    (question, answer, score, feedback))

    conn.commit()
    conn.close()