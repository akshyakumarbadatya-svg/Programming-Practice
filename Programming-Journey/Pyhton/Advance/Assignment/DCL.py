'''
DCL : data control language
    Manage Database Security by controlling user access 
   > GRANT : to give specific permission 
    syntax:
        GRANT ALL PRIVILLEGES ON database_name.* To 'username'@localhost';
        GRANT SELECT,INSERT ON database_name.'table_name' To 'username'@localhost';
        
   > REVOKE : to take that permission back:
        REVOKE ALL PRIVILEGES ON database_name.* from 'username'@'localhost'
        REVOKE UPDATE ON database_name.table_name FROM 'username'@'localhost'
        REVOKE insert,update ON database_name.table_name FROM 'username'@'localhost'
'''
