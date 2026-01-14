import os
from dotenv import load_dotenv
from email.message import EmailMessage
import ssl
import smtplib


def run():
    load_dotenv()

    email_sender="emailgenerico@gmail.com"
    password = os.getenv("PASSWORD")
    email_reciver="quienrecibiraeleamail@gmail.com"

    subjet="asunto"
    body="""
    mensaje por default
    hola buen dia
    que tengan un buendia
    """
    em = EmailMessage()
    em["From"] = email_sender
    em ["To"] = email_reciver
    em ["Subject"] = subjet
    em.set_content(body)

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com",465,context=context) as smtp:
        smtp.login(email_sender,password)
        smtp.sendmail(email_sender,email_reciver,em.as_string())

