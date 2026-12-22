import dis
import sqlite3 
from datetime import datetime
import os

def clear_screen():
    if os.name == 'nt': 
        os.system('cls')
    else: 
        os.system('clear')
    print()

def initialize_database():
    conn = sqlite3.connect('devlog.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    content TEXT, 
    timestamp DATETIME)''')
    print()
    conn.commit()
    conn.close()

def add_entry(content):
    now = datetime.now().strftime("%m/%d/%Y")
    conn = sqlite3.connect('devlog.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO entries ( content, timestamp) VALUES (?,?)', (content, now))
    print()
    conn.commit()
    conn.close()

def list_entries():
    conn = sqlite3.connect('devlog.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM entries')
    entries = cursor.fetchall()
    for entry in entries:
        print(f'{entry[2]}: {entry[0]} - {entry[1]}')
        print()
    conn.close()

def remove_entry(id):
    conn = sqlite3.connect('devlog.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM entries WHERE id = ?', (id,))
    conn.commit()
    print()
    conn.close()

def help_me():
    print('--------------------------------------')
    print('clear : clears screen/console.')
    print('quit or q : cleanly quits the journal application aka devlog.')
    print('list or ls : will list all the current entries inside of the database.')
    print('remove or delete : This will allow you to enter an integer ID of the entry you want to remove')
    print()
    print('Thank you, let me know if there is anything else I can do')
    print('---------------------------------------')
