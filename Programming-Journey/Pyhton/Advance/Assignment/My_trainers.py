
#!  Step-1 : we need to install the module pymysql -(python pip install pymysql) then
#! Step-2 : To work with mysql we must have to import it

import pymysql 

#! Step-3 : connecting to mysql server - pymysql.connect() 

connection_obj = pymysql.connect(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password='root',
    database = 'pyspider_hub'
)

#! Step - 4 : cursor() allow us to perform any operation in mysql server


cursor_obj = connection_obj.cursor()
# print("Database Connected Sucessfully")

#! Step - 5 : to execute Mysql Query we have an execute() Method


# cursor_obj.execute("Show databases")
# for i in cursor_obj:
#     print(i)    #show databases---

# ----Creating Database------
'''
cursor_obj.execute("Create Database pyspider_hub")
print("Database Created !")    '''




# ---------Creating Table -----

"""Table_creating_Query = '''Create table trainers(
                            Id int auto_increment primary key,
                            Fullname varchar(30),
                            Age int(3),
                            expertise varchar(30),
                            location varchar(100),
                            Gender varchar(5)
                            )'''
cursor_obj.execute(Table_creating_Query)"""

# inserting Multiple rows --
"""
query=('''  insert into trainers(Fullname,Age,expertise,location,Gender)
            values(%s,%s,%s,%s,%s)
       
       ''')
values = [
    ("M E Irshan",35,"Python,Statics","Karnataka","Male"),
    ("Rahul S",33,"Django,DSA","Bengaluru","Male"),
    ("Mustaqueem",30,"Webtech","Karnataka","Male"),
    ("Poornima S",27,"Python-Advance","Bengaluru","Female"),
    ("Sneha R",28,"Python-library,BigData","Karnataka","Female"),
    ("Vishnu Priya",35,"Python-library,Statics","Karnataka","Male"),
    ("Karthikeyan Kaliyappan ",27,"Oracle SQL,Flask","Tamilnadu","Male"),
    ("Sontosh Kumar R",27,"Gen-AI,Machine Learning","Tamilnadu","Male"),
    ("Jitendra Kumar",28,"Apptitude","Maharastra","Male"),
    ("Saket Ranjan Singh",25,"Devops","Bengaluru","Male")
    
]
cursor_obj.executemany(query,values)
connection_obj.commit()
print(cursor_obj.rowcount,"Data Got Inserted 😊!")  """


#! Step-6 : Whenever We Make any Changes(Create,Delete,Update,Rename) We need to Use Commit() For change will happen otherwise you can use autocommit().


# Updating--Column Constraints

"""
# cursor_obj.execute('alter table trainers Modify Gender varchar(8)')
# connection_obj.commit()
# print(cursor_obj.rowcount "Rows Got Modified 😊!")
 """

#! Step:7 - First Close -'cursor_obj.close()' beacuse it present inside the connection obj if you close the connection obj 1st it unable to close.
# cursor_obj.close()
#! Step:8 - then 'connection_obj.close()' 
# connection_obj.close()
"""print("Connection Closed, Sorry You can't perform any operation ")
"""