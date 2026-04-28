import sqlite3

# connect to database (this creates database.db file)
conn = sqlite3.connect("database.db")

# create users table
conn.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)''')

# create places table
conn.execute('''CREATE TABLE IF NOT EXISTS places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    location TEXT,
    image TEXT
)''')

conn.commit()
conn.close()

print("Tables created successfully!")
import sqlite3

# Connect to your database
conn = sqlite3.connect('database.db')
c = conn.cursor()

# Add the 'type' column to places table
try:
    c.execute("ALTER TABLE places ADD COLUMN type TEXT;")
    print("Column 'type' added successfully.")
except sqlite3.OperationalError as e:
    print("Column might already exist:", e)

# Commit changes and close
conn.commit()
conn.close()