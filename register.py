import otp_module
username=input('Enter Username: ')
otp=otp_module.generate_otp()
print(f'Generated otp: {otp}')
user_otp=int(input('Enter otp: '))
if user_otp==otp:
    print('Registration Successful')
else:
    print('Registration Unsucessful')
