import sqlite3
import random
import string

def generate_random_filename():
  letters = string.ascii_lowercase
  return ''.join(random.choice(letters) for i in range(8)) + '.py'

random_filename = generate_random_filename()

script_content = '''import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER
)""")

conn.commit()
conn.close()
print('SQLite table \\'users\\' created successfully.')
'''

with open(random_filename, 'w') as f:
    f.write(script_content)

print(random_filename)