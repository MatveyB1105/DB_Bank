import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

# Инициализация Faker
fake = Faker()

# Подключение к базе данных
conn = sqlite3.connect('bank_database.db')
cursor = conn.cursor()

# Вставка данных для таблицы Customer
def insert_customers(n):
    customers = []
    for _ in range(n):
        CustomerID = fake.unique.random_int(min=1, max=10000)
        FullName = fake.name()
        DateOfBirth = fake.date_of_birth(minimum_age=18, maximum_age=80)
        Address = fake.address()
        PhoneNumber = fake.phone_number()
        PassportNumber = fake.bothify(text='??######')
        CustomerType = random.choice(['individual', 'corporate'])
        customers.append((CustomerID, FullName, DateOfBirth, Address, PhoneNumber, PassportNumber, CustomerType))
    cursor.executemany("INSERT INTO Customer VALUES (?, ?, ?, ?, ?, ?, ?)", customers)
    conn.commit()

# Вставка данных для таблицы Account
def insert_accounts(n):
    accounts = []
    for _ in range(n):
        AccountID = fake.unique.random_int(min=1, max=10000)
        CustomerID = random.randint(1, 1000)
        AccountNumber = fake.bban()
        AccountType = random.choice(['current', 'savings'])
        Balance = round(random.uniform(0, 100000), 2)
        OpenDate = fake.date_this_decade()
        CloseDate = None if random.random() > 0.2 else fake.date_this_decade()
        accounts.append((AccountID, CustomerID, AccountNumber, AccountType, Balance, OpenDate, CloseDate))
    cursor.executemany("INSERT INTO Account VALUES (?, ?, ?, ?, ?, ?, ?)", accounts)
    conn.commit()

# Вставка данных для таблицы Deposit
def insert_deposits(n):
    deposits = []
    for _ in range(n):
        DepositID = fake.unique.random_int(min=1, max=10000)
        CustomerID = random.randint(1, 1000)
        DepositAmount = round(random.uniform(1000, 50000), 2)
        InterestRate = round(random.uniform(1, 10), 2)
        StartDate = fake.date_this_decade()
        EndDate = None if random.random() > 0.2 else fake.date_this_decade()
        deposits.append((DepositID, CustomerID, DepositAmount, InterestRate, StartDate, EndDate))
    cursor.executemany("INSERT INTO Deposit VALUES (?, ?, ?, ?, ?, ?)", deposits)
    conn.commit()

# Вставка данных для таблицы Branch
def insert_branches(n):
    branches = []
    for _ in range(n):
        BranchID = fake.unique.random_int(min=1, max=10000)
        BranchName = fake.company()
        Address = fake.address()
        Phone = fake.phone_number()
        branches.append((BranchID, BranchName, Address, Phone))
    cursor.executemany("INSERT INTO Branch VALUES (?, ?, ?, ?)", branches)
    conn.commit()

# Вставка данных для таблицы Employee
def insert_employees(n):
    employees = []
    for _ in range(n):
        EmployeeID = fake.unique.random_int(min=1, max=10000)
        BranchID = random.randint(1, 100)
        FullName = fake.name()
        Position = fake.job()
        HireDate = fake.date_this_decade()
        employees.append((EmployeeID, BranchID, FullName, Position, HireDate))
    cursor.executemany("INSERT INTO Employee VALUES (?, ?, ?, ?, ?)", employees)
    conn.commit()

# Вставка данных для таблицы Visit
def insert_visits(n):
    visits = []
    for _ in range(n):
        VisitDate = fake.date_this_year()
        CustomerID = random.randint(1, 1000)
        EmployeeID = random.randint(1, 1000)
        visits.append((VisitDate, CustomerID, EmployeeID))
    cursor.executemany("INSERT INTO Visit VALUES (?, ?, ?)", visits)
    conn.commit()

# Вставка данных для таблицы Loan
def insert_loans(n):
    loans = []
    for _ in range(n):
        LoanID = fake.unique.random_int(min=1, max=10000)
        LoanAmount = round(random.uniform(5000, 500000), 2)
        InterestRate = round(random.uniform(1, 10), 2)
        StartDate = fake.date_this_decade()
        EndDate = StartDate + timedelta(days=random.randint(365, 1825))
        Status = random.choice(['active', 'closed'])
        loans.append((LoanID, LoanAmount, InterestRate, StartDate, EndDate, Status))
    cursor.executemany("INSERT INTO Loan VALUES (?, ?, ?, ?, ?, ?)", loans)
    conn.commit()

# Вставка данных для таблицы LoanPayment
def insert_loan_payments(n):
    payments = []
    for _ in range(n):
        PaymentID = fake.unique.random_int(min=1, max=10000)
        PaymentDate = fake.date_this_year()
        PaymentAmount = round(random.uniform(100, 10000), 2)
        payments.append((PaymentID, PaymentDate, PaymentAmount))
    cursor.executemany("INSERT INTO LoanPayment VALUES (?, ?, ?)", payments)
    conn.commit()

# Вставка данных для таблицы UserLoan
def insert_user_loans(n):
    user_loans = []
    for _ in range(n):
        LoanID = random.randint(1, 1000)
        CustomerID = random.randint(1, 1000)
        PaymentID = random.randint(1, 1000)
        user_loans.append((LoanID, CustomerID, PaymentID))
    cursor.executemany("INSERT INTO UserLoan VALUES (?, ?, ?)", user_loans)
    conn.commit()

# Запуск вставки данных
insert_customers(1000)
insert_accounts(1000)
insert_deposits(1000)
insert_branches(100)
insert_employees(1000)
insert_visits(1000)
insert_loans(1000)
insert_loan_payments(1000)
insert_user_loans(1000)

# Закрытие соединения
conn.close()