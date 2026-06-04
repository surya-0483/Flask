from flask import Flask
import random
app = Flask(__name__)
#HOME PAGE
@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>Flask Web App</title>
    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Arial, Helvetica, sans-serif;
        }

        body{
            background:linear-gradient(135deg,#4facfe,#00f2fe);
            min-height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
        }

        .container{
            width:80%;
            max-width:900px;
            background:white;
            padding:40px;
            border-radius:20px;
            box-shadow:0 10px 30px rgba(0,0,0,0.2);
            text-align:center;
        }

        h1{
            color:#333;
            margin-bottom:10px;
            font-size:42px;
        }

        p{
            color:#666;
            margin-bottom:30px;
        }

        .links{
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
            gap:20px;
            margin-top:20px;
        }

        .card{
            background:linear-gradient(135deg,#667eea,#764ba2);
            padding:25px;
            border-radius:15px;
            transition:0.3s;
        }

        .card:hover{
            transform:translateY(-8px);
        }

        .card a{
            color:white;
            text-decoration:none;
            font-size:20px;
            font-weight:bold;
        }

    </style>
</head>
<body>

<div class="container">
    <h1>🚀 Flask Web Application</h1>
    <p>Explore different Flask routes with stylish pages.</p>

    <div class="links">

        <div class="card">
            <a href="/about">About Page</a>
        </div>

        <div class="card">
            <a href="/contact">Contact Page</a>
        </div>

        <div class="card">
            <a href="/generated_otp">Generate OTP</a>
        </div>

        <div class="card">
            <a href="/dynamic_url/Surya">Dynamic URL</a>
        </div>

        <div class="card">
            <a href="/dashboard">Dashboard</a>
        </div>

    </div>
</div>

</body>
</html>
'''
#ABOUT PAGE
@app.route('/about')
def about():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>About</title>
    <style>
        body{
            background:#111827;
            color:white;
            font-family:Arial;
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }

        .box{
            background:#1f2937;
            padding:40px;
            border-radius:20px;
            width:60%;
            text-align:center;
            box-shadow:0 0 20px rgba(255,255,255,0.1);
        }

        h1{
            color:#00d4ff;
            margin-bottom:20px;
        }

        a{
            color:#00d4ff;
            text-decoration:none;
        }
    </style>
</head>
<body>

<div class="box">
    <h1>About This Project</h1>
    <p>This is a beautiful Flask web application created using Python, HTML, and CSS.</p>
    <br>
    <a href="/">⬅ Back to Home</a>
</div>

</body>
</html>
'''
#CONTACT PAGE
@app.route('/contact')
def contact():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>Contact</title>

    <style>
        body{
            background:linear-gradient(to right,#ff9966,#ff5e62);
            font-family:Arial;
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }

        .contact-box{
            background:white;
            padding:40px;
            border-radius:20px;
            width:400px;
            text-align:center;
        }

        h1{
            margin-bottom:20px;
            color:#333;
        }

        p{
            margin:10px 0;
            color:#555;
        }

        a{
            text-decoration:none;
            color:#ff5e62;
            font-weight:bold;
        }
    </style>
</head>
<body>

<div class="contact-box">
    <h1>Contact Us</h1>
    <p>📧 Email: jaggumantrisurya@gmail.com</p>
    <p>📱 Phone: 7842832801</p>
    <p>📍 Location: Andhra Pradesh</p>
    <br>
    <a href="/">⬅ Back Home</a>
</div>

</body>
</html>
'''
#OTP PAGE
@app.route('/generated_otp')
def generated_otp():
    otp = random.randint(1000, 9999)
    return f'''
<!DOCTYPE html>
<html>
<head>
    <title>Generated OTP</title>

    <style>

        body{{
            background:linear-gradient(135deg,#11998e,#38ef7d);
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
            font-family:Arial;
        }}

        .otp-box{{
            background:white;
            padding:50px;
            border-radius:20px;
            text-align:center;
            width:400px;
            box-shadow:0 10px 30px rgba(0,0,0,0.2);
        }}

        h1{{
            color:#333;
            margin-bottom:20px;
        }}

        .otp{{
            font-size:50px;
            color:#11998e;
            font-weight:bold;
            letter-spacing:10px;
            margin:20px 0;
        }}

        a{{
            text-decoration:none;
            color:#11998e;
            font-weight:bold;
        }}

    </style>
</head>

<body>

<div class="otp-box">
    <h1>Your OTP</h1>

    <div class="otp">{otp}</div>

    <a href="/">⬅ Back Home</a>
</div>

</body>
</html>
'''
#DYNAMIC URL
@app.route('/dynamic_url/<name>')
def dynamic(name):
    return f'''
<!DOCTYPE html>
<html>
<head>
    <title>Dynamic URL</title>

    <style>

        body{{
            background:linear-gradient(135deg,#fc466b,#3f5efb);
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
            font-family:Arial;
        }}

        .box{{
            background:white;
            padding:50px;
            border-radius:20px;
            text-align:center;
            width:500px;
        }}

        h1{{
            color:#333;
            margin-bottom:20px;
        }}

        span{{
            color:#3f5efb;
        }}

        a{{
            text-decoration:none;
            color:#fc466b;
            font-weight:bold;
        }}

    </style>
</head>

<body>

<div class="box">
    <h1>Welcome <span>{name}</span> 👋</h1>

    <p>This page uses Dynamic URLs in Flask.</p>

    <br>

    <a href="/">⬅ Back Home</a>
</div>

</body>
</html>
'''
#DASHBOARD PAGE
@app.route('/dashboard')
def dashboard():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>Dashboard</title>

    <style>

        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Arial;
        }

        body{
            background:#f3f4f6;
        }

        .navbar{
            background:#111827;
            color:white;
            padding:20px;
            text-align:center;
            font-size:28px;
            font-weight:bold;
        }

        .dashboard{
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
            gap:20px;
            padding:40px;
        }

        .card{
            background:white;
            padding:30px;
            border-radius:20px;
            box-shadow:0 5px 15px rgba(0,0,0,0.1);
            transition:0.3s;
        }

        .card:hover{
            transform:scale(1.05);
        }

        .card h2{
            margin-bottom:10px;
            color:#111827;
        }

        .card p{
            color:#555;
        }

        .home-btn{
            display:block;
            width:200px;
            margin:20px auto;
            text-align:center;
            background:#111827;
            color:white;
            padding:15px;
            border-radius:10px;
            text-decoration:none;
        }

    </style>
</head>

<body>

<div class="navbar">
    📊 Dashboard
</div>

<div class="dashboard">

    <div class="card">
        <h2>Users</h2>
        <p>Total Active Users: 120</p>
    </div>

    <div class="card">
        <h2>Revenue</h2>
        <p>Monthly Revenue: ₹50,000</p>
    </div>

    <div class="card">
        <h2>Orders</h2>
        <p>Total Orders: 350</p>
    </div>

    <div class="card">
        <h2>Performance</h2>
        <p>Server Running Smoothly 🚀</p>
    </div>

</div>

<a class="home-btn" href="/">⬅ Back Home</a>

</body>
</html>
'''
#RUN APP
if __name__ == '__main__':
    app.run(debug=True)
