import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import polars
import psutil
from datetime import datetime
import dotenv, os


def calculate_metrics():
    cpu_usage = psutil.cpu_percent(interval=1)
    virtual_memory = psutil.virtual_memory()
    disk_info = psutil.disk_usage('/')

    system_metrics = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'cpu_percent': cpu_usage,
        'memory_total(GB': virtual_memory.total / (1024 ** 3),
        'memory_used(GB)': virtual_memory.used / (1024 ** 3),
        'memory_free(GB)': virtual_memory.free / (1024 ** 3),
        'disk_total(GB)': disk_info.total / (1024 ** 3),
        'disk_used(GB)': disk_info.used / (1024 ** 3)
    }

    return system_metrics


def send_email():
    dotenv.load_dotenv()
    email_from = os.getenv('EMAIL_FROM')
    email_to = os.getenv('EMAIL_TO')
    password = os.getenv('PASSWORD')

    if not all([email_from, password, email_to]):
        raise ValueError("One or more email environment variables (EMAIL_FROM, PASSWORD, EMAIL_TO) are not set. Please check your .env file.")

    # server = smtplib.SMTP('smtp.126.com', 587)
    # server.starttls()

    server = smtplib.SMTP_SSL('smtp.126.com', 465)
    server.login(email_from, password)

    msg = MIMEMultipart()
    msg['From'] = email_from
    msg['To'] = email_to
    msg['subject'] = 'Hello there !'

    message_body = f"""
        Hi, 
        Here are the current system metrics:
        {calculate_metrics()}
        
        Regards,
        Your Python Script
    """

    msg.attach(MIMEText(message_body, 'plain'))

    server.send_message(msg)


df = polars.DataFrame(calculate_metrics())
file_path = 'system_metrics.csv'
file_exists = os.path.exists(file_path)

with open(file_path, 'ab') as f:
    df.write_csv(f, include_header=not file_exists)

send_email()
print("Email sent successfully!")
