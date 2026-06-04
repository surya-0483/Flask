'''
Login Validation
-----------------
---> This login validationn is the process of verifying whether the username or email and password entered by a user are correct or not
---> Authenticates users
---> Prevent unauthorized users

from flask import Flask, render_template, request
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        if username=="Surya" and password=="Surya@14":
            return 'Login Successful'
        else:
            return 'Invalid Credentials'
    return render_template("login.html")
app.run(debug=True)

Session
-------
--> A session is a server-side storage mechanism used to store user-specific information across multiple requests

why it is needed
-----------------
-->The normal HTTP is a stateless protocol, which means it doesnot remember previous request, but the sessions help maintain user information while they
navigate through the application..... session['username']='admin'

types
------
client-side sessions
---------------------
--> the data stored in the users side
server-side sessions
--------------------
-->the data stored in the server

from flask import Flask, render_template, request, session
app=Flask(__name__)
app.secret_key="mysecretkey"
@app.route("/")
def login():
    session["username"]='surya'
    session["password"]='1234'
    return "Session Created"
app.run(debug=True)

from flask import Flask, session
from datetime import datetime, timedelta
app=Flask(__name__)
app.secret_key="mysecretkey"
app.permanent_session_lifetime=timedelta(minutes=1)
@app.route("/")
def login():
    session.permanent=True
    session['username']='admin'
    return "session created"
app.run(debug=True)
'''
