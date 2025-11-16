from django.core.mail import send_mail
from time import sleep
from celery import shared_task

@shared_task
def notify_customers(message):
    print('Sending 10000 emails')
    print(message)
    sleep(10)
    print('Emails sent')
    #send_mail('subject', 'message', 'info@demartechx.com', ['demartechx.com'])  