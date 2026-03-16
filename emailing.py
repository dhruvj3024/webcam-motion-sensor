import smtplib
from io import BytesIO
from PIL import Image
from email.message import EmailMessage
SENDER = "webcamdetectsendmail@gmail.com"
PASSWORD = "qypk vonr vzda yqab"
RECEIVER = "webcamdetectsendmail@gmail.com"
def send_email(image_path):
    email_message = EmailMessage()
    email_message["Subject"] = "Motion detected on webcam!"    
    email_message.set_content("")
    

    with open(image_path,"rb") as file:
        content=file.read()
    
    img=Image.open(BytesIO(content))
    
    email_message.add_attachment(content, maintype="image", subtype=img.format.lower())
    
    
    gmail=smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    
if __name__=="__main__":
    send_email(image_path=fr"images\31.png")