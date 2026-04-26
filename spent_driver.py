from docopt import docopt
from tabulate import tabulate
import sqlite3 as db
from datetime import datetime
import sys

def init():
    conn = db.connect("spent.db")
    cur = conn.cursor()
    sql = '''
    create table if not exists expenses (
        amount number,
        category string,
        message string,
        date string
        )
    '''
    cur.execute(sql)
    conn.commit()

def log(amount, category, message=""):
    date = str(datetime.now())
    data = (amount, category, message, date)
    conn = db.connect("spent.db")
    cur = conn.cursor()
    sql = 'INSERT INTO expenses VALUES (?, ?, ?, ?)'
    cur.execute(sql, data)
    conn.commit()

def view(category=None):
    conn = db.connect("spent.db")
    cur = conn.cursor()
    if category:
        sql = '''
        select * from expenses where category = '{}'
        '''.format(category)
        sql2 = '''
        select sum(amount) from expenses where category = '{}'
        '''.format(category)
    else:
        sql = '''
        select * from expenses
        '''.format(category)
        sql2 = '''
        select sum(amount) from expenses
        '''.format(category)
    cur.execute(sql)
    results = cur.fetchall()
    cur.execute(sql2)
    total_amount = cur.fetchone()[0]

    return total_amount, results
def viewCata():
    print("########################## Data Display Menu ##########################")
    print("If you DON'T have an account be sure to create one!")  
    print("1.View While Info")
    print("2.View a Specific Catatgory") ##List all the catagory avilable it's an option
    print("3.Main Menu")
    vc = input("root@cipherkey~# ")
    if vc == '1':
        viewWI()
    elif vc == '2':
        vsc()
    elif vc == '3':
        main()
def viewWI(category=None):
    print("########################## Whole informarion ##########################")
    conn = db.connect("spent.db")
    cur = conn.cursor()
    sql = '''
    select * from expenses
    '''.format(category)
    sql2 = '''
    select sum(amount) from expenses
    '''.format(category)
    cur.execute(sql)
    results = cur.fetchall()
    cur.execute(sql2)
    total_amount = cur.fetchone()[0]
    amount, results = view(category)
    print("Total expense: ", amount)
    print(tabulate(results))
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr == 'y' or rqr == 'Y':
        viewWI()
    elif rqr == 'n' or rqr == 'N':
        viewCata()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()


def vsc(category=None):
    print("########################## Catagory informarionn ##########################")
    vsci = input("Enter the category(Case Sensitive): ")
    category = vsci
    
    conn = db.connect("spent.db")
    cur = conn.cursor()
    sql = '''
    select * from expenses where category = '{}'
    '''.format(category)
    sql2 = '''
    select sum(amount) from expenses where category = '{}'
    '''.format(category)
    cur.execute(sql)
    results = cur.fetchall()
    cur.execute(sql2)
    total_amount = cur.fetchone()[0]

    amount, results = view(category)
    print("Total expense: ", amount)
    print(tabulate(results))
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr == 'y' or rqr == 'Y':
        vsc()
    elif rqr == 'n' or rqr == 'N':
        viewCata()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()

def insrtData():
    print("If you DON'T have an account be sure to create one!")  
    anmt = input("Enter The Amount: ")
    cagry = input("Enter The Catagory: ")
    msg = input("Enter the Message: ")
    amount = float(anmt)
    log(amount, cagry, msg)
    print("Data Inserted!!")
    rqr = input("Enter data again? 'y' to enter 'n' to Main Menu: ")
    if rqr == 'y' or rqr == 'Y':
        insrtData()
    elif rqr == 'n' or rqr == 'N':
        main()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()
def exportDataEXcel():
    print("This feature is not available...")
        
def main():
    print("\t\t\t Welcome to Cipherkey Expense Manager")
    print("1.Create User Profile")
    print("2.View Information")
    print("3.Insert Data")
    print("4.Export Data On Excel")
    print("5.Exit")
    cup = input("root@cipherkey~# ")

    if cup == '1':
        init()
        print("User Profile Created")
        main()
    elif cup == '2':
        viewCata()
    elif cup =='3':
        insrtData()
    elif cup =='4':
         exportDataEXcel()
    elif cup == '5':
        print("Exiting...")
        sys.exit()
    else:
        main()

main()