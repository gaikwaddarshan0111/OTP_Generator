#=============================
# Importing Files
#=============================

#used to send email using SMTP protocol
import smtplib

#used for generating secure random otp
import secrets

#used to track OTP expiry time
import time

#used to create plain text for email content
from email.mime.text import MIMEText

#used to create complete email structure
# like sender , receiver , subject and content
from email.mime.multipart import MIMEMultipart




#===========================================
# Sender Email Config
#===========================================

#Declaring sender email 
sender_email = "gaikwaddarshan0111@gmail.com"
sender_password = "lppy pozv rnuo kggd"


#===========================================
# OTP Generation Function
#===========================================
def generate_otp(length=4):
    digits = '0123456789'
    return ''.join(secrets.choice(digits) for _ in range(length))

otp = generate_otp()
print(f"Generated OTP: {otp}")


#===========================================
# Send OTP email function
#===========================================

def send_otp_email(receiver_email, otp):

    #email subject
    subject = "OTP for your account verification"

    #email body
    body = f"""
Hello,

Your OTP for account verification is : {otp}

This OTP is valid only for 3 minutes.

Caution: Do not share this OTP with anyone.

"""
    
    #create email object
    msg = MIMEMultipart()

    #sender email
    msg['From'] = sender_email

    #receiver email
    msg['To'] = receiver_email

    #email subject
    msg['Subject'] = subject

    #email body
    msg.attach(MIMEText(body, 'plain'))


    try:
        #connect to SMTP server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()

        #login to sender email
        server.login(sender_email, sender_password)

        #send email
        server.send_message(msg)

        print("OTP email sent successfully!")
    
    except Exception as e:
        print(f"Failed to send OTP email: {e}")
        print(e)


#===========================================
# Main Function 
# Taking receiver email input
receiver_email = input("Enter receiver email: ")

# Generate OTP
otp = generate_otp()

# Send OTP Email
send_otp_email(receiver_email, otp)


# =========================
# OTP TIMER
# =========================

# Store OTP creation time
created_time = time.time()

# OTP expiry duration in seconds
# 180 seconds = 3 minutes
expiry_seconds = 180

print("OTP is valid for 3 minutes")


# =========================
# VERIFY OTP
# =========================

# User enters OTP
user_otp = input("Enter received OTP: ")

# Current system time
current_time = time.time()


# =========================
# VALIDATION LOGIC
# =========================

# Check whether OTP expired or not
if current_time - created_time <= expiry_seconds:

    # Verify OTP
    if user_otp == otp:

        print("OTP Verified Successfully")

    else:

        print("Invalid OTP")

else:

    print("OTP Expired")