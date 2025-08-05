import sqlite3
#connect to a database (creates a new one if it does)
conn=sqlite3.connect('mydatabase.db')
cursor=conn.cursor()
#define table structure
cursor.execute('''
       CREATE TABLE IF NOT EXISTS users(
           id INTEGER PRIMARY KEY,
           username TEXT NOT NULL,
           age INTEGER,
           email TEXT UNIQUE
        )
    ''')
#commit the transaction
conn.commit()

users=[
      ('Bob',25,'bob@example.com'),
      ('Charlie',35,'charlie@example.com')
]
cursor.executemany("INSERT INTO users(username,age,email)VALUES(?,?,?)",users)
conn.commit()
cursor.execute("SELECT * FROM users")
cursor.execute("DELETE FROM users WHERE username = 'Bob'")
conn.commit()