import mysql.connector
import json
from flask import make_response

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
            return make_response({"payload": result}, 200)
        else:
            return make_response({"message": "No users found"}, 204)
        # return "User signup model method called"
        
    def user_adduser_model(self,data):
        try:
            self.cur.execute(f"INSERT INTO user (name,email,phone,role,password) VALUES ('{data['name']}','{data['email']}','{data['phone']}','{data['role']}','{data['password']}')")
            return make_response({"message": "User added successfully"}, 201)
        except:
            return make_response({"message": "Failed to add user"}, 400)
    
    def user_updateuser_model(self,data):
        self.cur.execute(f"UPDATE user SET name='{data['name']}', email='{data['email']}', phone='{data['phone']}', role='{data['role']}', password='{data['password']}' WHERE id={data['id']}")
        if self.cur.rowcount>0:
            return make_response({"message": "User updated successfully"}, 200)
        else:
            return make_response({"message": "Nothing to update"}, 204)
        
    def user_deleteuser_model(self,data):
        self.cur.execute(f"DELETE FROM user WHERE id={data['id']}")
        if self.cur.rowcount>0:
            return make_response({"message": "User deleted successfully"}, 200)
        else:
            return make_response({"message": "User not found"}, 404)
        
        
    def user_updateinfo_model(self,data,id):
        req="UPDATE user SET "
        for key in data:
            req+= f"{key}='{data[key]}',"
        req=req.rstrip(",")
        req+= f" WHERE id={id}"
        print(req)
        self.cur.execute(req)
        if self.cur.rowcount>0:
            return make_response({"message": "User info updated successfully"}, 201)
        else:
            return make_response({"message": "Nothing to update"}, 204)
        
    def user_pagination_model(self,limit,page):
        try:
            limit=int(limit)
            page=int(page)
            start=(page*limit)-limit
            self.cur.execute(f"SELECT * FROM user LIMIT {start},{limit}")
            result= self.cur.fetchall()
            if len(result)>0:
                return make_response({"payload": result, "current_page": page, "limit":limit}, 200)
            else:   
                return make_response({"message": "No users found"}, 204)
        except:
            return make_response({"message": "Invalid limit or page number"}, 400)
        
        
    
                