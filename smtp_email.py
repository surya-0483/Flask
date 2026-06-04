'''
import smtplib
from email.message import EmailMessage
sender = "sjagguma@gitam.in"
password = "ekwz bvas tqpq meua"
msg = EmailMessage()
msg['Subject'] = "Registration"
msg['From'] = sender
msg['To'] = "jaggumantrisurya@gmail.com"
msg.set_content("Registration Successful")
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()


import os
import random
from itsdangerous import URLSafeTimedSerializer
secret_key = os.urandom(32).hex()
print(secret_key)
serializer = URLSafeTimedSerializer("{secret_key}")
token = serializer.dumps(
 "jaggumantrisurya@gmail.com",
 salt="otp-verification"
)
email = serializer.loads(
 token,
 salt="otp-verification",max_age=300
)
print(email)

#generate otp and send to another mail
import random
import smtplib
from email.message import EmailMessage
username=input('Enter user name: ')
otp=random.randint(1000,9999)
str_otp=str(otp)
print('OTP Sucessfully sent to the mail')
sender = "sjagguma@gitam.in"
password = "ekwz bvas tqpq meua"
msg = EmailMessage()
msg['Subject'] = "Registration"
msg['From'] = sender
msg['To'] = "jaggumantrisurya@gmail.com"
msg.set_content(str_otp)
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
'''
server.quit()
