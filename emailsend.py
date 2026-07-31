

#import required modules
import smtplib
from email.mime.multipart import MIMEMULTIPART
from email.mime.text import MIMEText

# server config parammeters
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT= 587
SENDER_EMAIL = "YOUR email"
PASSKEY = "YOU app passkey"


def singleEmailSend(to_email:str, subject:str, body:str):
    msg = MIMEMultipart()
    msg['To'] = to_email
    msg['Subject'] = subjectmsg.attach(MIMEText(body, 'plain'))
    try:
        # start server
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        #star server
        server.starttls()
        #login to server
        server.login(SENDER_EMAIL, PASSKEY)
        # send email
        server.sendmail(SENDER_EMAIL< to_email,msg.asstring())
        # quit server
        server.quit()
        return "Successfully email send"
    except Exception as e:
        print(f"Something wrong while sending an email to {to_email}:{e}")
# read inputs
email = input("Enter Receiver email address:")
subject = input("Enter email subject:")
body = input("Enter email body")
print(asingleEmailSend(to_email=email, subject=subject, body=body))
