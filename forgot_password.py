'''
Forgot Password
----------------
---> A forgot password feature allows users to reset their password, if they cannot remember it.
---> Instead of showing the old password, the application sends a new secure password reset link to the users registered mail address...

from flask import Flask, render_template, request, flash
app=Flask(__name__)
app.secret_key="secret_key"
@app.route('/forgot-password',methods=['GET','POST'])
def forgot_password():
    if request.method == 'POST':
        email=request.form['email']
        flash("Password reset link has been sent to you email")
    return render_template('forgot_password.html')
if __name__=="__main__":
    app.run(debug=True)

Token Generation
-----------------
---> The flask application commonly use the itsdangerous library to generate secure tokens

from itsdangerous import URLSafeTimedSerializer
token=serializer.dumps(email,salt='password-reset-salt')

Token Validation
-----------------
email=serializer.loads(token,salt='password-reset-salt,max_age=600)

note:- the max_age is the time-line to the generated link which os 10 mins
'''
