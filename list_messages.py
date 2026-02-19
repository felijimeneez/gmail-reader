import os
import sys
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from concurrent.futures import ThreadPoolExecutor


if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TOKEN_DIR = os.path.join(BASE_DIR, "tokens")
CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials.json")


# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def process_account(token_file, alias):

    print(f'Procesando {token_file}')

    creds = None
    token_path = os.path.join(TOKEN_DIR, token_file)

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
        creds = flow.run_local_server(port=0)

    elif creds.expired and creds.refresh_token:
        creds.refresh(Request())

    elif not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_PATH, SCOPES
        )
        creds = flow.run_local_server(port=0)

    with open(token_path, "w") as token:
        token.write(creds.to_json())

    account_messages = []

    try:
        service = build("gmail", "v1", credentials=creds)

        query = "is:unread AND newer_than:2d AND (category:personal OR category:social)"
            
        results = service.users().messages().list(
            userId="me",
            labelIds=["INBOX"],
            q=query,
            maxResults=10
        ).execute()

        messages = results.get("messages", [])

        for message in messages:
            msg = service.users().messages().get(
                userId="me",
                id=message["id"],
                format="metadata",
                metadataHeaders=["From", "To", "Subject", "Date"]
            ).execute()

            headers = msg["payload"]["headers"]

            sender = recipient = subject = date = None

            for header in headers:
                if header["name"] == "From":
                    sender = header["value"]
                elif header["name"] == "To":
                    recipient = header["value"]
                elif header["name"] == "Subject":
                    subject = header["value"]
                elif header["name"] == "Date":
                    date = header["value"]

            account_messages.append({
                "from": sender,
                "to": recipient,
                "subject": subject,
                "date": date
            })

    except HttpError as error:
        print(f"An error occurred: {error}")

    return alias, account_messages

def get_messages():


    token_accounts = {
        # this is hardcoded for now, i should change it later
        # fill with: file_name.json : alias
        # example: "work_token.json" : "Work" 
    }

    all_accounts_data = {}

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [
            executor.submit(process_account, token_file, alias)
            for token_file, alias in token_accounts.items()
        ]

        for future in futures:
            alias, messages = future.result()
            all_accounts_data[alias] = messages

    return all_accounts_data
