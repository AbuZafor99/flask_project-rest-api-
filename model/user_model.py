import mysql.connector
import json

class user_model():
    def __init__(self):
        try:
            self.con=mysql.connector.connect(
                host="localhost",
                user="root",
                password="1418897827",
                database="flask_tutorial"
            )
            self.con.autocommit=True
            self.cur=self.con.cursor(dictionary=True)
            print("Database connected successfully")
        except:
            print("Database connection failed")
            
    def user_getalluser_model(self):
        self.cur.execute("SELECT * FROM user")
        result= self.cur.fetchall()
        if len(result)>0:
            return {"payload": result}
        else:
            return {"message": "No users found"}
        # return "User signup model method called"
        
    def user_adduser_model(self,data):
        self.cur.execute(f"INSERT INTO user (name,email,phone,role,password) VALUES ('{data['name']}','{data['email']}','{data['phone']}','{data['role']}','{data['password']}')")
        return {"message": "User added successfully"}
    
    def user_updateuser_model(self,data):
        self.cur.execute(f"UPDATE user SET name='{data['name']}', email='{data['email']}', phone='{data['phone']}', role='{data['role']}', password='{data['password']}' WHERE id={data['id']}")
        if self.cur.rowcount>0:
            return {"message": "User updated successfully"}
        else:
            return {"message": "Nothing to update"}
        
    def user_deleteuser_model(self,data):
        self.cur.execute(f"DELETE FROM user WHERE id={data['id']}")
        if self.cur.rowcount>0:
            return {"message": "User deleted successfully"}
        else:
            return {"message": "User not found"}
                