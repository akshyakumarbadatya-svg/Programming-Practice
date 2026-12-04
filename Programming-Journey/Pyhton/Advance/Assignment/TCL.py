from My_trainers import cursor_obj,connection_obj
'''TCL : Transaction Control Language
       Manage,Control or regulate sequence of changes in a database ,ensuring data integrity by defining 
       transaction boundaries like Commit OR rollback.
       Syntax:  commit ;  - to save Changes  
       Syntax:  Rollback ; - to Undo/revert/discard the changes  
'''
#! commit : to save Changes
query = ''' Update trainers
            set location ='Bengaluru'
            where id = 1
'''
cursor_obj.execute(query)
# connection_obj.commit()
# print(cursor_obj.rowcount,"Got Updated !")

#! Rollback :  to Undo/revert/discard the changes '--Doubt--' 
# connection_obj.rollback()
# print(cursor_obj.rowcount,"Rollback Sucessful 😀!")


