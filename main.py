import sqlite3
from datetime import datetime

conn = sqlite3.connect('notes.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS notes
             (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, content TEXT, created_at TEXT)''')

def create_note():
    title = input('Enter note title: ')
    content = input('Enter note content: ')
    created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    c.execute("INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)", (title, content, created_at))
    conn.commit()

def read_notes():
    c.execute("SELECT * FROM notes")
    rows = c.fetchall()
    for row in rows:
        print(f'ID: {row[0]}')
        print(f'Title: {row[1]}')
        print(f'Content: {row[2]}')
        print(f'Created at: {row[3]}')
        print('------------------------')

def update_note():
    id = int(input('Enter note ID: '))
    c.execute("SELECT * FROM notes WHERE id = ?", (id,))
    row = c.fetchone()
    if row:
        title = input('Enter new note title: ')
        content = input('Enter new note content: ')
        c.execute("UPDATE notes SET title = ?, content = ? WHERE id = ?", (title, content, id))
        conn.commit()
    else:
        print('Note not found')

def delete_note():
    id = int(input('Enter note ID: '))
    c.execute("SELECT * FROM notes WHERE id = ?", (id,))
    row = c.fetchone()
    if row:
        c.execute("DELETE FROM notes WHERE id = ?", (id,))
        conn.commit()
    else:
        print('Note not found')

while True:
    print('1. Create note')
    print('2. Read notes')
    print('3. Update note')
    print('4. Delete note')
    print('5. Exit')
    choice = int(input('Enter your choice: '))
    if choice == 1:
        create_note()
    elif choice == 2:
        read_notes()
    elif choice == 3:
        update_note()
    elif choice == 4:
        delete_note()
    elif choice == 5:
        break
    else:
        print('Invalid choice')

conn.close()