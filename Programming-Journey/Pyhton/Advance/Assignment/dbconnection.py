import pymysql
connection_obj = pymysql.connect(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = 'root',
    database = 'trainer'
    
)
cursor_obj = connection_obj.cursor()
# check_connection_establish.execute("create table if not exists all_trainer(id int primary key auto_increment, Name varchar(20), Age int(3), gender varchar(7))")
# print("Table created successfully...")  

query = "insert into all_trainer(Name,Age,gender) values(%s,%s,%s)"
values = [
    ("M.e irshaan",38,"Male"),
    ("Poornima",27,"Female"),
    ("Mustaqueem",30,"Male"),
    ("Ruchhita",28,"Female"),
    ("Anupriya",27,"Female"),
    ("Vishnu",32,"Male"),
    ("Karthik",31,"Male")
]

# cursor_obj.executemany(query,values) 
# connection_obj.commit()
# print(cursor_obj.rowcount,"Got inserted")
cursor_obj.execute("alter table all_trainer drop column id")
connection_obj.commit()
cursor_obj.close()
connection_obj.close()



