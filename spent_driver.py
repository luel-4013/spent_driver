from docopt import docopt
from tabulate import tabulate
import sqlite3 as db
import datetime
import sys,getpass

def connectdb():
    conn = db.connect("spent.db")
    cur = conn.cursor()
    
def selock():
	# FILE BASED VERIFICATION WILL BE ADDED AT THE END OF THIS PROJECT
	pswd = getpass.getpass('This program is protected by SE!! Please enter password to continue: ')
	if pswd == 'a': # YOUR PASSWORD GOES HERE
		print('Verification successful!!')
		main()
	else:
		sys.exit()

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
    date = datetime.datetime.now()
    new_date = date.strftime("%a,"+"%b-"+"%Y"+" %I:"+"%M"+"%p")
    data = (amount, category, message, new_date)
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
    print("1.View Whole Info")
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
    #fetchingdata()
    conn = db.connect("spent.db")
    cur = conn.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    cur.execute(sql2)
    total_amount = cur.fetchone()[0]
    amount, results = view(category)
    print("Total expense: ", amount)
    print(tabulate(results))
    #confirmuser(viewWI, viewCata)
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr == 'y' or rqr == 'Y':
        viewWI()
    elif rqr == 'n' or rqr == 'N':
        viewCata()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()
        
def confirmuser(retry_func, menu_func):
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr.lower() == 'y' or rqr == 'Y':
        retry_func()
    elif rqr.lower == 'n' or rqr == 'N':
        menu_func()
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
    fetchingdata()

    amount, results = view(category)
    print("Total expense: ", amount)
    print(tabulate(results))
    #confirmuser(vsc, viewCata)
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr.lower() == 'y' or rqr == 'Y':
        vsc()
    elif rqr.lower == 'n' or rqr == 'N':
        viewCata()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()
    
def fetchingdata():
    conn = db.connect("spent.db")
    cur = conn.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    cur.execute(sql2)
    total_amount = cur.fetchone()[0]

def insrtData():
    print("If you DON'T have an account be sure to create one!")  
    anmt = input("Enter The Amount: ")
    cagry = input("Enter The Catagory: ")
    msg = input("Enter the Message: ")
    amount = float(anmt)
    log(amount, cagry, msg)
    print("Data Inserted!!")
    #confirmuser(insrtData, main)
    rqr = input("Display data again? 'y' to enter 'n' to Main Menu: ")
    if rqr == 'y' or rqr == 'Y':
        insrtData()
    elif rqr == 'n' or rqr == 'N':
        main()
    else:
        print("You IDIOT!! What are you doing here if can't read? tragdolite.")
        sys.exit()
        
def expensedata(category=None):
    conn = db.connect("spent.db")
    cur = conn.cursor()
    sql = '''
    select * from expenses
    '''.format(category)
    sql2 = '''
    select sum(amount) from expenses
    '''.format(category)
    fetchingdata()
    amount, results = view(category)
    print("Total expense: ", amount)
    
def incomedata():
	print('\nYour current balance is: 4585567.54')
	print('1.Add income\n2.Modify existing balance')
	ind = input()
	if ind == '1':
		addincome()
	elif ind == '2':
		modbal()
	else:
		incomedata()
		
def addincome():
	print('Add income!')
	
def modbal():
	print('Modify balance')
	sys.exit


def main():
    print("\t\t\t Welcome to Cipherkey Expense Manager")
    print("1.Create User Profile")
    print("2.View Information")
    print("3.Income") #was Insert data
    print("4.Expense")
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
        #incomedata()
    elif cup =='4':
         expensedata()
    elif cup == '5':
        print("Exiting...")
        sys.exit()
    else:
        main()

#main()
#Fix sql,connection, repeation, user input, fetching
selock()
