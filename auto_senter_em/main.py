import smtplib
import json
import schedule
import time

with open('config.json') as file:
    config = json.load(file)

def send_email():
    try:
        message = f"From: {config['sender']}\nTo: {config['receiver']}\nSubject: {config['subject']}\n\n{config['messages'][0]}"

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(config['sender'], config['password'])

        print("Login successful")
        server.sendmail(config['sender'], config['receiver'], message)
        print("Email sent successfully")
        server.quit()
    except Exception as e:
        print(f"Failed to send email: {e}")

schedule.every().day.at(config["time"]).do(send_email)

schedule.every(10).seconds.do(send_email)

while True:
    schedule.run_pending()
    time.sleep(1)
