import psycopg2


def connectDB(dbname, usrname, pwd, address, portnum):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


connectDB("IITM", "postgres", "", "127.0.0.1", "5432")


def createTable(dbname, usrname, pwd, address, portnum):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
        cur = conn.cursor()  # create new cursor
        cur.execute("""
                    CREATE TABLE EMPLOYEE \
                            (emp_num INT PRIMARY KEY NOT NULL, \
                             emp_name VARCHAR(40) NOT NULL, \
                             department VARCHAR(40) NOT NULL )""")
        conn.commit()
        print("Table created successfully")
        cur.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


createTable("IITM", "postgres", "", "127.0.0.1", "5432")


def deleteRecord(dbname, usrname, pwd, address, portnum, num, name, dept):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
        cur = conn.cursor()  # create new cursor
        cur.execute("DELETE FROM EMPLOYEE WHERE emp_num = %s", (num,))
        conn.commit()
        print("Total number of rows inserted:", cur.rowcount)
        cur.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


deleteRecord("IITM", "postgres", "", "127.0.0.1", "5432", 110, "Bashkar", "HR")


def insertRecord(dbname, usrname, pwd, address, portnum, num, name, dept):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
        cur = conn.cursor()  # create new cursor
        cur.execute(
            "INSERT INTO EMPLOYEE (emp_num, emp_name, department) VALUES (%s, %s, %s)",
            (num, name, dept),
        )
        conn.commit()
        print("Total number of rows inserted:", cur.rowcount)
        cur.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


insertRecord("IITM", "postgres", "", "127.0.0.1", "5432", 110, "Bashkar", "HR")


def selectALL(dbname, usrname, pwd, address, portnum, dept, num):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
        cur = conn.cursor()  # create new cursor
        cur.execute("SELECT emp_num, emp_name, department FROM EMPLOYEE")
        rows = cur.fetchall()
        for row in rows:
            if not None:
                print(
                    print(
                        "Employee ID = ",
                        row[0],
                        ", NAME = ",
                        row[1],
                        ", DEPARTMENT = ",
                        row[2],
                    )
                )
                print(1)
        print("Total number of rows changed:", cur.rowcount)
        cur.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


selectALL("IITM", "postgres", "", "127.0.0.1", "5432", "DR", 110)


def updateRecord(dbname, usrname, pwd, address, portnum, dept, num):
    conn = None
    try:
        # connect to postgreSQL database
        conn = psycopg2.connect(
            database=dbname, user=usrname, password=pwd, host=address, port=portnum
        )
        print("Database connected successfully")
        cur = conn.cursor()  # create new cursor
        cur.execute(
            "UPDATE EMPLOYEE set department = %s where emp_num = %s", (dept, num)
        )
        conn.commit()
        print("Total number of rows inserted:", cur.rowcount)
        cur.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    finally:
        if conn:
            conn.close()  # close the connection


updateRecord("IITM", "postgres", "", "127.0.0.1", "5432", "DR", 110)
