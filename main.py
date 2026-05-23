import requests
from bs4 import BeautifulSoup as bs
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import datetime
from dotenv import load_dotenv
import os

load_dotenv()

now = datetime.datetime.now()

content = ''

def extractNews(url):
    flag = 0
    print('Extracting Hacker News Stories...')
    cnt = ''
    cnt += ('<b>HN top Stories:<b>\n'+'<br>'+'-'*50+'<br>')
    response = requests.get(url)
    content = response.content
    soup = bs(content,'html.parser')
    for i,tag in enumerate(soup.find_all('span',attrs={'class':'titleline'})):
        cnt += ((str(i+1)+' :: '+ '<a href="' + tag.a.get('href') + '">' + tag.text + '</a>' + "\n" + '<br>') if tag.text!='More' else '')
        flag = 1
    
    return [cnt, flag]

cnt, flag = extractNews("https://news.ycombinator.com/")
print(cnt)
content += cnt
if flag:
    content += ('<br>-------<br>')
    content += ('<br><br>End of Message')

    print("Composing Email...")

    SERVER = 'smtp.gmail.com'
    PORT = 587
    FROM = os.getenv('GMAIL')
    TO = os.getenv('GMAIL')
    PASS = os.getenv('PASS')

    msg = MIMEMultipart()

    msg['Subject'] = 'Top News Stories HN [Automated Email]' + ' ' + str(now.day) + '-' + str(now.month) + '-' + str(now.year)
    msg['From'] = FROM
    msg['To'] = TO

    msg.attach(MIMEText(content, 'html'))

    print("Initializing Server...")

    server = smtplib.SMTP(SERVER, PORT)
    server.set_debuglevel(1)
    server.ehlo()
    server.starttls()
    server.login(FROM, PASS)
    server.sendmail(FROM, TO, msg.as_string())

    print('Email Sent...')

    server.quit()
else:
    print("no content to send.")