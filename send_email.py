import smtplib, ssl, os
from email.message import EmailMessage

SMTP_SERVER ="smtp.gmail.com"
SMTP_PORT=587
SENDER = os.getenv("SENDER_EMAIL")
APP_PASSWORD= os.getenv("GMAIL_APP_PW")

DEFAULT_RECIPIENTS=(os.getenv("REVIEWERS") or "").split(",") or ["nagendra18052000@gmail.com","nagendra1805200@gmail.com"]
RECIPIENTS = ["nagendra18052000@gmail.com"]

# def send_email(report_path, subject,recipients=None, html_body=None, text_body=None):
#     if not SENDER or not APP_PASSWORD:
#         raise ValueError("Set SENDER_EMAIL and APP_PASSWORD in environment variables. ")
#     recipients=recipients or [r for r in DEFAULT_RECIPIENTS if r]
#     msg=EmailMessage()
#     msg['Subject']=subject
#     msg['From']=SENDER
#     msg['To']=",".join(recipients)
#     msg.set_content(text_body or "Please see the attached report.")
#     if html_body:
#         msg.add_alternative(html_body,xxsubtype="html")
#     with open(report_path, "rb") as f:
#         data =f.read()
#     msg.add_attachment(
#         data,
#         maintype='application',
#         subtype='vnd.openxmlformats-officedocument.wordprocessingml.document',
#         filename=os.path.basename(report_path)
#     )
#     ctx = ssl.create_default_context()
#     with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as srv:
#         srv.starttls(context=ctx)
#         srv.login(SENDER, APP_PASSWORD)
#         srv.send_message(msg)
#     print(f"Email sent: {subject}")





def send_report():
    msg= EmailMessage()
    msg['Subject']="Banking Domain Weekly Update - US & INDIA (REVIEW COPY)"
    msg['From']=SENDER
    msg['To']= ", ".join(RECIPIENTS)
    msg.set_content(""" Hi Team, Please check.""")
    with open("Banking_Update_Report.docx","rb") as f:
        data = f.read()
        msg.add_attachment(data, maintype='application',
                           subtype='vnd.openxmlformats-officedocument.wordprocessingml.document',
                           filename='Banking_Update_Report.docx')

        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as srv:
            srv.starttls(context=context)
            srv.login(SENDER, APP_PASSWORD)
            srv.send_message(msg)
        print("Email sent for review.")

if __name__=="__main__":
    send_report()
