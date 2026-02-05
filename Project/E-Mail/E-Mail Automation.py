#Email Automation

import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def otp_generation():

    otp = random.randint(100000,999999)

    return otp

def sending_mail(sender_mail, sender_password, receiver_mail, otp):

    mail = MIMEMultipart()
    mail["To"] = receiver_mail
    mail["From"] = sender_mail
    mail["Subject"] = "OTP Verification"

    text = f"Your OTP for Verification is {otp}. It is valid for 5 mins only. Please enter the OTP."

    body = MIMEText(text, "plain")
    mail.attach(body)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_mail, sender_password)
    server.send_message(mail)
    server.quit()

    print("OTP sent successfully. Please check your E-Mail.")

def otp_verification(otp):

    user_otp = int(input("Enter the OTP you received : "))

    if user_otp == otp:
        print("OTP Verification Successful.")

    else:
        print("You entered incorrect OTP.")

otp = otp_generation()
sender_mail = "mvenkatapraveen8343@gmail.com"
sender_password = "nvap gqra joea cepa"
receiver_mail = input("Enter the Receiver Mail : ")

sending_mail(sender_mail, sender_password, receiver_mail, otp)

otp_verification(otp)
