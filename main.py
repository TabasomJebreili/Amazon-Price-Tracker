from bs4 import BeautifulSoup
import requests
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()
email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")
amazon_url = "https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"
headers = {
    "Accept-Language": "en-US,en;q=0.9",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
}
response = requests.get(amazon_url, headers=headers)
response.raise_for_status()
contents = response.text

soup = BeautifulSoup(contents, "html.parser")
print(soup.prettify())
price = float(soup.select_one("span[aria-hidden='true'] span.a-price-whole").get_text())
print(price)
product_title = soup.find(name="span", id="productTitle").get_text()
product_title = product_title.replace("é", "e")
print(product_title)
product_link = soup.select_one("div a#bylineInfo").get("href")
print(product_link)

server = smtplib.SMTP("smtp.gmail.com", port=587)
server.starttls()

if price < 100:
    server.login(email, password)
    to_address = os.getenv("TO_EMAIL")
    subject = "Amazon Price Alert"
    body = f"{product_title} is now {price} dollars\n{product_link}"
    email_text = f"Subject: {subject}\n\n{body}"
    server.sendmail(email, to_address, email_text)
