# 📧 Auto Email Scheduler

A simple Python automation script that sends scheduled emails using Gmail SMTP.  
It can send daily reminders or test messages at a custom interval using the [`schedule`](https://pypi.org/project/schedule/) library.

---

## 🚀 Features
- Send automatic emails via Gmail SMTP  
- Schedule daily messages or test intervals  
- Easy configuration via `config.json`  
- Simple and clean Python code  

---

## 🧩 Requirements
- Python 3.8 or newer  
- Installed libraries:
  ```bash
  pip install schedule
⚙️ Setup
Clone this repository:

bash
Копировать код
git clone https://github.com/your-username/auto-email-scheduler.git
cd auto-email-scheduler
Create your own config.json file:

json
Копировать код
{
  "messages": ["Don't forget to check your email for the latest updates!"],
  "time": "09:00",
  "sender": "your_email@gmail.com",
  "receiver": "receiver@example.com",
  "subject": "Daily Reminder",
  "password": "your_app_password_here"
}
⚠️ Important: Use a Gmail App Password instead of your normal Gmail password.

Run the script:

bash
Копировать код
python main.py
🧠 Example Output
nginx
Копировать код
Login successful
Email sent successfully
🕒 Scheduling
The script runs two schedules by default:

Daily at the time set in config["time"]

Every 10 seconds (for testing)

You can remove or change them inside main.py:

python
Копировать код
schedule.every().day.at(config["time"]).do(send_email)
schedule.every(10).seconds.do(send_email)
🛡️ Security
Do not upload your real credentials or config.json to GitHub.

Add config.json to .gitignore before pushing your repo:

arduino
Копировать код
config.json
💡 Author
Created with ❤️ by Sasha Bidniak
