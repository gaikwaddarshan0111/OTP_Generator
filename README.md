# OTP Generator [Python]

This project is a simple and secure **4-digit OTP Generator** developed using Python.

The generated OTP is sent to the receiver's email address and remains valid for **3 minutes**. After the expiry time, the OTP becomes invalid.

## Features

* Generates secure 4-digit OTP
* Sends OTP via email
* OTP expiry time of 3 minutes
* Simple and beginner-friendly Python project

---

# Libraries Used

## `smtplib`

Used to send emails using the SMTP (Simple Mail Transfer Protocol).

## `secrets`

Used to generate secure and random OTP values.

## `time`

Used to track OTP expiry time.

---

# Requirements

* Python installed on your system
* Internet connection
* Sender email account with SMTP authentication enabled

---

# Email Authentication Setup

To send OTP emails successfully, authentication from the sender email is required.

For Gmail accounts:

1. Enable 2-Step Verification
2. Generate an App Password
3. Use the generated App Password in the Python code instead of your normal Gmail password

---

# How to Run

1. Clone the repository:

```bash
git clone https://github.com/gaikwaddarshan0111/OTP_Generator.git
```

2. Navigate to the project folder:

```bash
cd OTP_Generator
```

3. Run the Python file:

```bash
python otp_generator.py
```

4. Enter the receiver's email address when prompted.

5. The OTP will be sent to the provided email address.

---

# Project Purpose

This project was created to understand:

* Python email automation
* SMTP protocol
* Secure OTP generation
* Time-based validation systems

---

# Author

Darshan Gaikwad
