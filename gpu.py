#docstring- GPU database application
#imports
import sqlite3
#contants and variables
DB = 'task8.db'

#functions
def print_all_GPUs():
    '''print all the GPUs nicely'''
    db = sqlite3.connect(DB)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM gpu')
    results = cursor.fetchall()
    for result in results:
        print(result)
    db.close()

def print_all_GPUs_by_speed():
    '''print all the GPUs by speed'''
    db = sqlite3.connect(DB)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM gpu ORDER BY speed DESC;')
    results = cursor.fetchall()
    for result in results:
        print(result)
    db.close()

def print_all_GPUs_by_price():
    '''print all the GPUs by price'''
    db = sqlite3.connect(DB)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM gpu ORDER BY price DESC;')
    results = cursor.fetchall()
    for result in results:
        print(result)
    db.close()

def print_all_GPUs_by_manufacturer():
    '''print all the GPUs by manufacturer'''
    db = sqlite3.connect(DB)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM gpu ORDER BY manufacturer DESC;')
    results = cursor.fetchall()
    for result in results:
        print(result)
    db.close()
#main code
while True:
    user_input = input(
'''
What would you like to do?
1. Print all GPUs
2. Print all GPUs by speed
3. Print all GPUs by price
4. Print all GPUs by manufacturer
5. Exit
''')
    if user_input == '1':
        print_all_GPUs()
    elif user_input == '2':
        print_all_GPUs_by_speed()
    elif user_input == '3':
        print_all_GPUs_by_price()
    elif user_input == '4':
        print_all_GPUs_by_manufacturer()
    elif user_input == '5':
        break
    else:
        print('That was not an option\n')