import sqlite3

### connecting to sqlite3

connection=sqlite3.connect("students.db")

### Creating a cursor object to insert data, create table
Cursor=connection.cursor()

### creating the table
table_info="""
Create table IF NOT EXISTS STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);
"""

Cursor.execute(table_info)

### Inserting some records 
Cursor.execute('''Insert Into STUDENT values('Asif','Artificial Intelligence','A1',96)''')
Cursor.execute('''Insert Into STUDENT values('Ahmad','App Develoment','B1',87)''')
Cursor.execute('''Insert Into STUDENT values('Umer','Cloud','C1',81)''')
Cursor.execute('''Insert Into STUDENT values('Hammad','Web Development','A2',90)''')

### Dispay all inserted Records

print("Inserted Records are : \n")

data=Cursor.execute('''Select * from STUDENT''')

for row in data:
    print(row)
    
### Commit your changes in the db
connection.commit()
connection.close()