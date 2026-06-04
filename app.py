'''
web
---
(WWW): The world wide web is a collection of websites and webpages inside it,
connected through the network where user can access these websites using web browsers

web browser
-----------
A web browser is a software used to access and dispaly web pages (ex: google, firefox, opera)

web server
----------
A web server stores websites files and sends the webpages to users when they request through a browser

web application
---------------
A web application is a software that runs and sends inside a browser and allow user to interact with data and server online


from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask App</title>
        <style>
            body {
                margin: 0;
                padding: 0;
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(to right, #1e3c72, #2a5298);
                font-family: Arial, sans-serif;
            }

            .container {
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                text-align: center;
            }

            h1 {
                color: black;
                margin-bottom: 10px;
            }

            p{
                color: green;
                font-size: 18px;
            }

            button {
                margin-top: 20px;
                padding: 10px 20px;
                border: none;
                background-color: #1e3c72;
                color: white;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
            }

            button:hover {
                background-color: #16325c;
            }
        </style>
    </head>
    <body>

        <div class="container">
            <h1>Welcome to Flask Application</h1>
            <p>Your Flask app is running successfully 🚀</p>
            <button>Get Started</button>
        </div>

    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)

url_for()
---------
---> This flask function used to dynamically generate URLs for routes in the flask
---> This avoids hardcoding for URLs
---> Automatically updates urls if route changes
syntax ---> url_for('function name')

from flask import Flask, url_for
app=Flask(__name__)
@app.route('/')
def home():
    return 'Home Page'
@app.route('/about')
def about():
    return url_for('home')
if __name__=='__main__':
    app.run(debug=True)

Dynamic Routing
---------------
URL -> http://127.0.0.1:5000
---> The dynamic routing which means passing values through the URL, flask allows URL, flask allows URLs to accept variables...

from flask import Flask, url_for
app=Flask(__name__)
name='Surya'
@app.route('/')
def home():
    return f'welcome {name}'
@app.route('/student/<name>')
def student(name):
    return f'welcome {name}'
if __name__=='__main__':
    app.run(debug=True)

Static Route
-------------
--> Fixed URL
--> No parameters
--> same output

Dynamic Route
-------------
--> Variable URL
--> accepts parameters

from flask import Flask, redirect, url_for
app=Flask(__name__)
@app.route('/')
def home():
    return redirect(url_for('login'))
@app.route('/login')
def login():
    return 'login page'
if __name__='__main__':
    app.run(debug=True)
'''
# ROUTING, URL_FOR(),REDIRECTS AND URL CONVERSION

# url_for()
# ===========
# this flask function used to dynamically generate urls for routes in flask
#this avoids hardcoding urls
#automatically updates url if route changes

#syntax: url_for(endpoint, **values)

# from flask import Flask,url_for
# atm=Flask(__name__)
# @atm.route('/')
# def home():
#     return "Home Page"

# @atm.route('/about')
# def about():
#     return url_for('home')

# if __name__=="__main__":
#     atm.run(debug=True)
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

# Dynamic routing
# =================
# url -> http://127.0.0.1:5000/home/
# -- the dynamic routing means passing values through the url and where flask allows urls to accept variables...

# from flask import Flask,url_for
# atm=Flask(__name__)
# name="harshith varma"
# @atm.route('/')
# def home():
#     return f"welcome {name}"

# @atm.route('/about')
# def about():
#     return url_for('home')

# @atm.route('/student/<name>')
# def student(name):
#     return f"Welcome {name} to the student page"

# if __name__=="__main__":
#     atm.run(debug=True)


# STATIC ROUTING:
# ==================
# fixed url
# no parameters
# same output

# DYNAMIC ROUTE:
# ==================
# variable url
# accepts parameters




#FLASK REDIRECT() METHOD
#============================


# from flask import Flask,url_for,redirect
# atm=Flask(__name__)

# @atm.route('/')
# def home():
#     return redirect(url_for('login'))

# @atm.route('/login')
# def login():
#     return "Login Page"

# if __name__=="__main__":
#     atm.run(debug=True)                   
''' 
URL CONVERTERS:
========================
1.INT CONVERTER:
------------------------
THIS CONVERTOR ACCEPTS ONLY INTEGER VALUESIN THE URL AND CONVERTS THEM TO INTEGER IN THE VIEW FUNCTION
'''
# from flask import Flask,url_for,redirect
# day3=Flask(__name__)
# @day3.route('/marks/<int:num>')
# def marks(num):
#     return f"Marks={num}"

# @day3.route('/')
# def home():
#     return redirect(url_for('marks', num=90))

# if __name__=="__main__":
#     day3.run(debug=True)


'''2.FLOAT CONVERTER:
------------------------

from flask import Flask,url_for,redirect
day3=Flask(__name__)
@day3.route('/price/<float:num>')
def price(num):
    return f"Price={num}"

@day3.route('/')
def home():
    return redirect(url_for('price', num=90.98))

if __name__=="__main__":
    day3.run(debug=True)

'''


'''
UUID CONVERTER:
------------------------

from flask import Flask,url_for,redirect
day3=Flask(__name__)
@day3.route('/user/<uuid:user_id>')
def user(user_id):
    return f"uuid={user_id}"

@day3.route('/')
def home():
    return redirect(url_for('user', user_id='123e4567-e89b-12d3-a456-426614174000'))

if __name__=="__main__":
    day3.run(debug=True)

                                                                    HTTP Request Methods
                                                                    --------------------
This HTTP request methods are used for communication between a client (brower/app) and a server in web development and APIs

1.GET request
-------------
--> A GET request is used to retrive data from the server

from flask import Flask
app = Flask(__name__)
@app.route('/',methods=['GET'])
def home():
    return 'This is GET Request'
if __name__=='__main__':
    app.run(debug=True)

2.POST request
--------------
from flask import Flask, request
app = Flask(__name__)
@app.route('/submit', methods=['GET','POST'])
def submit():
    name = request.args.get('name')
    return f'Welcome {name}'
if __name__ == '__main__':
    app.run(debug=True)

after writting this code add this in url "/submit?name=Surya"

GET --> This GET method request is used to retrive data from server, data is visible
POST --> POST request is used to send data to the server
PUT --> PUT request is used to update existing data on the server
DELETE --> DELETE request is used to delete data from the server

Control Structures
-------------------
1.Conditions
eg :
{% if marks>=35%}
    <h2>Pass</h2>
{% else %}
    <h2>Fail</h2>
{% end if %}

2.Loops
eg:
{% for item in subject %}
    <p>{{item}}</p>
{% end for %}

Template Inheritance
--------------------
This allows one HTML file to reuse another HTML file

GET --> request.args.get
------------------------
--> Values through URL

POST --> request.form
----------------------
--> Data submitted from HTML

JSON data --> request.get_json()
--------------------------------
The structured data sent in API request

base.html:

<!DOCTYPE html>
<html>
<body>
<h1>Header Section</h1>
{% block content %}
{% endblock %}
<footer>Footer Section</footer>
</body>
</html>
home.html:
{% extends 'base.html' %}
{% block content %}
<h2>This is Home Page</h2>
{% endblock %}

Authenticating user Registration
---------------------------------
--> Authenticating in user registration that means verifying that a user is genuine before allowing to an application

SMTP
----
--> Simple Mail Transfer Protocol, it is used to send mail over the network
to use this have to import (smtplib)

Email Message
--------------
--> This is a class for pythons email.message module used to create email contect

Tokenization
-------------
--> Means generating secure tokens for email verification, password reset and otp verification

itsdangerous
------------
--> it is a python library used to generate security tokens
dumps()--> encoding function
loads()--> decoding function

Constructor parameters
----------------------
--> secret_key which is used for encrypting tokens
--> salt where this is additional layer for security
'''
