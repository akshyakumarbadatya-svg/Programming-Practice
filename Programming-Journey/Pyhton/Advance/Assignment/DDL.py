from My_trainers import connection_obj,cursor_obj
'''
1.  DDL : Data Definition Language:
    used to define and modify and removing table entirely.
    
    1.CREATE -Setup new Database ()
        SYNTAX: CREATE TABLE table_name;    --[Create Table already we have done with that]
    
    2.ALTER -Modifies the structure of existiong DataBase Object.
        SYNTAX: 
        > to change constraint:
            ALTER TABLE table_name MODIFY cloumn_name NEW_DATATYPE Constraints;
        > to add new column :
            ALTER TABLE table_name ADD 'New_cloumn_name' DATATYPE Constraints;
        > to change column name:
            ALTER TABLE table_name CHANGE 'old_cloumn_name' 'New_column_name' DATATYPE constraints;
        > to rename the table_name :
            ALTER TABLE 'old_name' RENAME TO 'new_name'
        > to drap a column :
             ALTER TABLE table_name DROP cloumn column_name;
                        
   
    3.DROP -it is used to permanently delete an entire table or database ,removing both its structural defintion and all the stored data.
        SYNTAX: DROP TABLE table_name;          #  to delete table_name
                DROP DATABASE database_name;    # to delete database
    4.TRUNCATE - remove all the data permanently from the database while leaving the data struture entire data and ready for new data. 
    
    SYNTAX: TRUNCATE TABLE 'table_name';
    
    5.RENAME - renaming table_name
        synatax :   RENAME TABLE 'old_table_name' TO 'new_table_name'

'''
#! Alter : > to change constraint:
            # ALTER TABLE table_name MODIFY cloumn_name NEW_DATATYPE Constraints;
            
Query1 = '''ALTER TABLE trainers MODIFY expertise varchar(40) NOT NULL'''
# cursor_obj.execute(Query)
# connection_obj.commit()
# print("Query OK")

# to check table structure : DESCRIBE pyspider_hub.trainers
#!>Alter : > to add new column :
            # ALTER TABLE table_name ADD 'New_cloumn_name' DATATYPE Constraints;
            
Query2 = "Alter table trainers ADD Salary int(6) Not Null"

# cursor_obj.execute(Query)
#!> Alter : > to change column name:
            # ALTER TABLE table_name CHANGE 'old_cloumn_name' 'New_column_name' DATATYPE constraints
Query3 = "Alter table trainers Change Salary Sal int not null"
# cursor_obj.execute(Query3)

#! ALTER : > to rename the table_name :
            # ALTER TABLE 'old_name' RENAME TO 'new_name'
Query4 = "Alter table trainers Rename to my_trainers"
# cursor_obj.execute(Query4)
# connection_obj.commit()
# print("Query OK, Renamed")
#! ALTER : > to drap a column :
            #  ALTER TABLE table_name DROP cloumn column_name;
Query5="Alter table my_trainers Drop column sal"
# cursor_obj.execute(Query5)
# connection_obj.commit()
# print("Query OK,Droped Sucessfully")


