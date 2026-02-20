import requests
from twilio.rest import Client

DEMO_MODE = True  #change to False to send SMS


def fetch_verse():
    """This function grabs a random bible verse using an api
    and returns the book,chapter, and verse
    """

    url = "https://quotes.rest/bible/vod.json"

    headers = { "Authorization": "Bearer Bible API key",
                "Accept": "application/json"
                }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

        book = data["contents"]["book"]
        chapter = data["contents"]["chapter"]
        verse = data["contents"]["verse"]

        return book, chapter, verse

    except Exception as e:
        print("Error fetching verse:", e)
        return None


def send_sms(message_body):
    """This function utilizes Twilio's api to send
     a msg from a twilio number to another number.
    """
    try:
        client = Client("Twilio_acc_SID", "Twilio_auth_token")

        message = client.messages.create(
            from_="Twilio phone number",
            to="Your phone number",
            body=message_body
        )

        print("SMS sent successfully!")
        print("Message SID:", message.sid)

    except Exception as e:
        print("Error sending SMS:", e)



def main():

    verse_data = fetch_verse()

    if verse_data:
        book, chapter, verse = verse_data

        full_message = (
            f"Hey there! Here is your bible verse of the day! "
            f"Today's chapter comes from {book} chapter {chapter}: {verse}"
        )

        if DEMO_MODE:
            print(full_message)
        else:
            send_sms(full_message)

    else:
        print("No verse available today.")


if __name__ == "__main__":
    main()