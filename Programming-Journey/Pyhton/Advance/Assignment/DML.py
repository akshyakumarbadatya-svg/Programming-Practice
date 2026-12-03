from My_trainers import connection_obj,cursor_obj
import datetime
'''
#!DML : Data Manipulation Language
        it is used insert or add,delete,update or modify the table datas.
    > Insert into : add data specifying col and values
            Syntax- INSERT INTO table 'col_1','col2' VALUES 'col1,col2'
    > Update :it updates the column value
            Syntax- UPDATE TABLE SET COLUMN = value 
                    where = condition;
    > DELETE : it deletes the row
            syntax - DELETE FROM TABLE WHERE = condition
    > SELECT : retrieve the data based on user query
                SELECT 'distinct(optional)' colmuns_name FROM TABLE
                WHERE = condition;
                

'''
# ? 1.insert Data:
"""
insert_query=''' insert into trainers(Fullname,Age,expertise,location,Gender)
                values(
                        "Tajuddin Shaik",
                        29,
                        "Selinum",
                        "Karnataka",
                        'Male'
                )
'''
cursor_obj.execute(insert_query)
connection_obj.commit()
print(cursor_obj.rowcount,"row got Inserted 🎉")
"""
#? 2.Update Data 

cursor_obj.execute ("update trainers set ID = 1 where Fullname='Poornima S'")
connection_obj.commit()
print(cursor_obj.rowcount,"row got updated ✔️")

# ? delete the data
"""
cursor_obj.execute ("Delete from trainers where Id= 21")
connection_obj.commit()
print(cursor_obj.rowcount,"row removed Sucessfully, Happy 😀")
"""
# ? Select - For Retriving The Records From database
"""
cursor_obj.execute ("Select * from trainers where Gender = 'Female' ")
retrieved_data = cursor_obj.fetchall()
for i in retrieved_data:
        print(f"Name Of the Trainer : {i[1]}")
"""
#! Fetching all data 
# cursor_obj.execute("select * from trainers")
# databases = cursor_obj.fetchall()
# for i in databases:
#         print(i)
cursor_obj.close()
connection_obj.close()
print(datetime.datetime.now(), "Connection Closed Sucessfully ✅")
