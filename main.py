from datetime import datetime
import pandas
import random
import smtplib
import os

# Email credentials from GitHub Secrets
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

# Get today's date using Angola timezone (UTC+1)
from zoneinfo import ZoneInfo

today = datetime.now(ZoneInfo("Africa/Luanda"))
today_tuple = (today.month, today.day)

# Read birthdays from CSV
data = pandas.read_csv("birthdays.csv")

# Create birthday dictionary
birthdays_dict = {
    (data_row["month"], data_row["day"]): data_row
    for (index, data_row) in data.iterrows()
}

# Check if today is someone's birthday
if today_tuple in birthdays_dict:

    birthday_person = birthdays_dict[today_tuple]

    # Select a random birthday letter
    file_path = f"letter_templates/letter_{random.randint(1, 3)}.txt"

    with open(file_path, encoding="utf-8") as letter_file:
        contents = letter_file.read()

    # Replace placeholder with person's name
    contents = contents.replace("[NAME]", birthday_person["name"])

    # Send birthday email
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()

        connection.login(
            user=MY_EMAIL,
            password=MY_PASSWORD
        )

        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=birthday_person["email"],
            msg=f"Subject: Happy Birthday!\n\n{contents}"
        )

    print(f"Birthday email sent to {birthday_person['name']}!")

else:
    print("No birthdays today.")
