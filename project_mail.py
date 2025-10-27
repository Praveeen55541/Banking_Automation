import gmail
email='********@gmail.com'#mention your gmail id
app_pass='***********'#mention your app password

def send_mail_for_openacn(to_mail,uacno,uname,upass,udate):
       con=gmail.GMail(email,app_pass)

       sub='Account Opened with union bank of india'
       body=f"""
       Dear {uname},
       Your account has been opened successfully with union bank of india and details are
       ACN=   {uacno}
       Pass= {upass}
       Open date = {udate}

        Kindly change your password when you login first time
        Thanks
        Union bank of india
        Noida
        """
       msg=gmail.Message(to=to_mail,subject=sub,text=body)
       con.send(msg)
       
def send_otp(to_mail,uname,uotp):
    con=gmail.GMail(email,app_pass)
    sub='Otp for password recovery'
    body=f"""Dear {uname} 
    Your OTP to get password = {uotp}
    
    Kindly verify this otp to application
    Thanks
    Unoion bank of india
    Noida
    """
    msg=gmail.Message(to=to_mail,subject=sub,text=body)
    con.send(msg)
     
    
     
