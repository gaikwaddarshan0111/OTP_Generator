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

#used to create UI
from tkinter import *
from tkinter import messagebox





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
# OTP VERIFICATION
# =========================

def verify_otp():

    #Get OTP from UI Entry Box
    user_otp = otp_entry.get()

    #current time
    current_time = time.time()

    #calculate time difference to check expiry
    time_diff = current_time - created_time

    #otp expiry time in seconds
    expiry_seconds = 180

    #check whether OTP is expired or not
    if time_diff > expiry_seconds:
        messagebox.showerror("Error", "OTP has expired. Please generate a new OTP.")
       
    else    :   

        # verify entered OTP
        if user_otp == otp:

            messagebox.showinfo(
                "Success",
                "OTP Verified Successfully ✅"
            )

        else:

            messagebox.showerror(
                "Failed",
                "Invalid OTP ❌"
            )


#===========================================
# Creating UI Window
#===========================================

root = Tk()
root.title("OTP Verification System")
root.geometry("400x200")
root.resizable(False, False)




#===========================================
# OTP Label
#===========================================
otp_label = Label(root, text="Enter OTP:", font=("Arial", 12))
otp_label.pack(pady=10)

#===========================================
# OTP Entry Box
#===========================================
otp_entry = Entry(root, font=("Arial", 14), width=30)
otp_entry.pack(pady=10)



#===========================================
# Verify OTP Button
#===========================================
verify_button = Button(root, text="Verify OTP", font=("Arial", 12), command=verify_otp)         
verify_button.pack(pady=10)

#===========================================
# Run Application
#===========================================
root.mainloop()