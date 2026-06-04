from flask import Flask, request, redirect, url_for, render_template_string
app = Flask(__name__)

class ATM:
    def __init__(self, name, mobile, pin, balance):
        self.user_info = {
            "Name": name,
            "Mobile Number": mobile,
            "ATM PIN": pin,
            "Balance": balance,
            "Transaction History": []
        }
        self.failed_attempts = 0
        self.account_blocked = False

    def validate_pin(self, user_pin):

        if self.account_blocked:
            return "blocked"

        if user_pin == self.user_info["ATM PIN"]:
            self.failed_attempts = 0
            return True

        self.failed_attempts += 1

        if self.failed_attempts >= 3:
            self.account_blocked = True
            return "blocked"

        return False

    def deposit(self, amount):
        if amount >= 1000 and amount % 100 == 0:
            self.user_info["Balance"] += amount
            self.user_info["Transaction History"].append(f"Deposited: ₹{amount}")
            return "Amount Deposited Successfully"
        return "Minimum deposit is 1000 and multiples of 100 only"

    def withdraw(self, amount):
        if amount <= self.user_info["Balance"] and amount % 100 == 0:
            self.user_info["Balance"] -= amount
            self.user_info["Transaction History"].append(f"Withdrawn: ₹{amount}")
            return "Please collect your cash"
        return "Insufficient balance or invalid amount"

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.user_info["ATM PIN"]:
            if len(new_pin) == 4:
                self.user_info["ATM PIN"] = new_pin
                return "PIN changed successfully"
            return "PIN must be 4 digits"
        return "Incorrect old PIN"

atm = ATM(
    name="Surya Jaggumantri",
    mobile="7842832801",
    pin="011971",
    balance=47238
)

style = """
<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, Helvetica, sans-serif;
}

body{
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:linear-gradient(135deg,#ff9a9e,#fad0c4,#fbc2eb,#a18cd1);
    background-size:400% 400%;
    animation:bg 10s ease infinite;
}

@keyframes bg{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

.container{
    width:420px;
    background:rgba(255,255,255,0.25);
    backdrop-filter:blur(12px);
    padding:35px;
    border-radius:25px;
    box-shadow:0 8px 30px rgba(0,0,0,0.2);
    text-align:center;
}

h1,h2,h3{
    color:#222;
    margin-bottom:20px;
}

input{
    width:100%;
    padding:14px;
    margin:12px 0;
    border:none;
    border-radius:12px;
    outline:none;
    font-size:16px;
    background:#ffffff;
}

input[type="submit"]{
    background:linear-gradient(135deg,#ff758c,#ff7eb3);
    color:white;
    font-weight:bold;
    cursor:pointer;
    transition:0.3s;
}

input[type="submit"]:hover{
    transform:scale(1.05);
}

a{
    display:block;
    text-decoration:none;
    background:linear-gradient(135deg,#43cea2,#185a9d);
    color:white;
    padding:13px;
    margin:12px 0;
    border-radius:12px;
    font-weight:bold;
    transition:0.3s;
}

a:hover{
    transform:translateY(-3px);
}

.balance{
    font-size:32px;
    font-weight:bold;
    color:#111;
    margin:20px 0;
}

ul{
    list-style:none;
}

li{
    background:#ffffff80;
    margin:10px 0;
    padding:12px;
    border-radius:10px;
    color:#222;
    font-weight:bold;
}
</style>
"""

@app.route("/")
def home():
    return render_template_string(f"""
    {style}
    <div class="container">
        <h1>🏧 ATM APPLICATION</h1>
        <a href='/login'>Login Here</a>
    </div>
    """)

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        pin = request.form["pin"]
        result = atm.validate_pin(pin)

        if result == True:
            return redirect(url_for("menu"))

        elif result == "blocked":
            return render_template_string(f"""
            {style}
            <div class="container">
                <h3>🚫 Your Account is temporarily blocked</h3>
                <h3>Please contact the customer care</h3>
            </div>
            """)

        else:
            attempts_left = 3 - atm.failed_attempts

            return render_template_string(f"""
            {style}
            <div class="container">
                <h3>❌ Invalid PIN</h3>
                <h3>{attempts_left} Attempts Remaining</h3>
                <a href='/login'>Try Again</a>
            </div>
            """)

    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>🔐 ATM Login</h2>
        <form method="POST">
            <input type="password" name="pin" placeholder="Enter ATM PIN">
            <input type="submit" value="Login">
        </form>
    </div>
    """)

@app.route("/menu")
def menu():
    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>💳 ATM MENU</h2>
        <a href='/deposit'>1. Deposit</a>
        <a href='/withdraw'>2. Withdraw</a>
        <a href='/balance'>3. Check Balance</a>
        <a href='/change_pin'>4. Change PIN</a>
        <a href='/history'>5. Transaction History</a>
        <a href='/'>6. Exit</a>
    </div>
    """)

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        amount = int(request.form["amount"])
        message = atm.deposit(amount)

        return render_template_string(f"""
        {style}
        <div class="container">
            <h3>{message}</h3>
            <a href='/menu'>Back</a>
        </div>
        """)

    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>💰 Deposit Money</h2>
        <form method="POST">
            <input type="number" name="amount" placeholder="Enter Amount">
            <input type="submit" value="Deposit">
        </form>
    </div>
    """)

@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        amount = int(request.form["amount"])
        message = atm.withdraw(amount)

        return render_template_string(f"""
        {style}
        <div class="container">
            <h3>{message}</h3>
            <a href='/menu'>Back</a>
        </div>
        """)

    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>💸 Withdraw Money</h2>
        <form method="POST">
            <input type="number" name="amount" placeholder="Enter Amount">
            <input type="submit" value="Withdraw">
        </form>
    </div>
    """)

@app.route("/balance")
def balance():
    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>🏦 Current Balance</h2>
        <div class="balance">₹ {atm.user_info['Balance']}</div>
        <a href='/menu'>Back</a>
    </div>
    """)

@app.route("/change_pin", methods=["GET", "POST"])
def change_pin():

    if request.method == "POST":

        old_pin = request.form["old_pin"]
        new_pin = request.form["new_pin"]
        message = atm.change_pin(old_pin, new_pin)

        return render_template_string(f"""
        {style}
        <div class="container">
            <h3>{message}</h3>
            <a href='/menu'>Back</a>
        </div>
        """)

    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>🔑 Change PIN</h2>
        <form method="POST">
            <input type="password" name="old_pin" placeholder="Enter Old PIN">
            <input type="password" name="new_pin" placeholder="Enter New PIN">
            <input type="submit" value="Change PIN">
        </form>
    </div>
    """)

@app.route("/history")
def history():

    history_data = ""

    for txn in atm.user_info["Transaction History"]:
        history_data += f"<li>{txn}</li>"

    return render_template_string(f"""
    {style}
    <div class="container">
        <h2>📜 Transaction History</h2>
        <ul>
            {history_data}
        </ul>
        <a href='/menu'>Back</a>
    </div>
    """)

if __name__ == "__main__":
    app.run(debug=True)
