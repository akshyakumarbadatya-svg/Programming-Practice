from My_trainers import cursor_obj,connection_obj
'''
DQL : Data Query Language
    which is the subset of SQL used to exclusively to retrieve data from a database.
    its primary command SELECT ,allowing to specify which columns and records to view 
    based on sepcific criteria.
    
    syntax: SELECT col_name,col2_name FROM table_name 
            Where = Condtion;
'''
#!Q1. WAQT select the Fullname,expertise and age of all trainers who are located in Karnataka and are older than 30.
query1 = '''Select Fullname,
                  expertise,
                    age
            FROM trainers
            WHERE location ='Karnataka'
            AND Age >= 30;
         '''
#!Q2.WAQT find to list distinct locations of all trainers specializing Python
query2='''  select distinct location 
            from trainers
'''

#!Q3.WAQTD in each location how many trainers there
query3=''' Select location,
                  count(*) as trainers
            from trainers
            group by location
'''

#? o/p:
""" ('Bengaluru', 3)
    ('Karnataka', 4)
    ('Tamilnadu', 2)
    ('Maharastra', 1)
"""
#!Q4.WAQ to find each are of expertise
query4 ='''Select expertise,
                  location as Area
            from trainers
'''
#? O/P:
# ('Python-Advance', 'Bengaluru')
# ('Python,Statics', 'Karnataka')
# ('Django,DSA', 'Bengaluru')
# ('Webtech', 'Karnataka')
# ('Python-library,BigData', 'Karnataka')
# ('Python-library,Statics', 'Karnataka')
# ('Oracle SQL,Flask', 'Tamilnadu')
# ('Gen-AI,Machine Learning', 'Tamilnadu')
# ('Apptitude', 'Maharastra')
# ('Devops', 'Bengaluru')
#!Q5.WAQT display average age of each trainers
query5 = '''   Select AVG(age)
                from trainers
'''
#? O/P:
# (Decimal('29.5000'),)
#!Q6.WAQT Display the maximum age of trainers gruoped by the gender
query6=''' Select max(age) 
                from trainers
            group by Gender
'''

#? O/P:
# (28,) - Female
# (35,) - Male

cursor_obj.execute(query6)
for i in cursor_obj:
    print(i)
# cursor_obj.close()
# connection_obj.close()

