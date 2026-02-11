import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# ============ CONFIG ============

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL = "sabarikrishnan994@gmail.com"        # YOUR EMAIL
PASSWORD = "aqpn gyqe fgux ipvk"     # APP PASSWORD

EMAIL_FILE = "gmail.txt"

DELAY = 20   # seconds (IMPORTANT)

# ================================


def load_emails(file):
    with open(file, "r") as f:
        return [line.strip() for line in f if line.strip()]


def main():

    emails = load_emails(EMAIL_FILE)

    print("Total emails:", len(emails))

    # Login
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(EMAIL, PASSWORD)

    print("Login successful\n")

    SUBJECT = "Inquiry About Internship Opportunities"

    MESSAGE = """
Respected Sir/Madam,

I hope this email finds you well.

My name is Sabari Krishnan R, and I am writing to inquire about any paid or unpaid internship opportunities currently available in your organization.

I am keen to gain practical industry experience and apply my skills in a real working environment. My current skill set includes:

• Programming: Python, HTML, CSS, JavaScript, Ruby
• Web Development: Basic Frontend & Backend
• Tools: Git, GitHub, VS Code
• Other Skills: Problem-solving, teamwork, quick learning, cybersecurity, ethical hacking

I am highly motivated, disciplined, and willing to learn new technologies to contribute effectively to your team.

I would be grateful if you could inform me about any available internship positions and the application process.

Thank you for your time and consideration. I look forward to your response.

Yours sincerely,
Sabari Krishnan R
sabarikrishnan994@gmail.com
"""

    sent = 0
    failed = 0

    for mail in emails:

        try:
            msg = MIMEMultipart()
            msg["From"] = EMAIL
            msg["To"] = mail
            msg["Subject"] = SUBJECT

            msg.attach(MIMEText(MESSAGE, "plain"))

            server.sendmail(EMAIL, mail, msg.as_string())

            sent += 1
            print("Sent to:", mail)

            time.sleep(DELAY)

        except Exception as e:

            failed += 1
            print("Failed:", mail, "|", e)

            time.sleep(DELAY)

    server.quit()

    print("\n==== REPORT ====")
    print("Sent:", sent)
    print("Failed:", failed)


if __name__ == "__main__":
    main()
