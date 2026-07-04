import smtplib

def send_email_alert(ip, attack):
    sender = "your_email@gmail.com"
    password = "your_password"
    receiver = "admin@gmail.com"

    message = f"""
    Subject: SOC Alert

    Threat Detected:
    IP: {ip}
    Type: {attack}
    """

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, message)
        server.quit()
        print("Alert sent")
    except Exception as e:
        print("Email failed:", e)