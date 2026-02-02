from app import app
from flask import request
import model.user_model as user_model

my_user=user_model.user_model()

@app.route("/user/getallusers",methods=["GET"])
def getalluser_controller():
    return my_user.user_getalluser_model()

@app.route("/user/adduser",methods=["POST"])
def adduser_controller():
    return my_user.user_adduser_model(request.form)

@app.route("/user/updateuser",methods=["PUT"])
def updateuser_controller():
    return my_user.user_updateuser_model(request.form)


@app.route("/user/deleteuser/<int:id>",methods=["DELETE"])
def deleteuser_controller(id):
    return my_user.user_deleteuser_model({"id": id})


@app.route("/user/updateinfo/<id>",methods=["PATCH"])
def user_updateinfo_controller(id):
    return my_user.user_updateinfo_model(request.form,id)

@app.route("/user/pagination/limit/<limit>/page/<page>",methods=["GET"])
def user_pagination_controller(limit,page):
    return my_user.user_pagination_model(limit,page)