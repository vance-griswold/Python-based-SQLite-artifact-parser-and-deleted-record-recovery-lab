import sqlite3

connection = sqlite3.connect("lab.db")
cursor = connection.cursor()

cursor.execute('''
               select *
               from messages
               ''')
row = cursor.fetchall()
print(row)
cursor.execute('''
               select *
               from calls
               ''')
row = cursor.fetchall()
print(row)
cursor.execute('''
               select *
               from contacts
               ''')
row = cursor.fetchall()
print(row)
cursor.execute('''
               select *
               from locations
               ''')
row = cursor.fetchall()
print(row)
connection.commit()
connection.close()
