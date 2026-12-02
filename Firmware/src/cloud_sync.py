
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct 20 13:40:27 2026
MIT License
"""

# Try upload depth estimate, depth error, site photo, flood flag, road
# obstruction flag, and timestamp to cloud storage
# Except network failure flag = true

# for past 24 hrs of archive data
# if network failure flag
# network failure flag = false
# Try upload depth estimate, depth error, site photo, flood flag, road
# obstruction flag, and timestamp to cloud storage
# Except network failure flag = true

import os
import json
import requests
import csv
from google.oauth2 import service_account
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from const import TOKEN_FILE
from const import DRIVE_SCOPES
from const import OAUTH_FILE
from const import SCOPES
from const import ARCHIVE_FILE
from const import SERVICE_ACCOUNT_FILE
from const import SPREADSHEET_ID
from const import PHOTOS_LOCATION
from const import DRIVE_FOLDER_ID


def get_drive_token():

    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE, DRIVE_SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                OAUTH_FILE, DRIVE_SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())

    return creds.token

# the access token to the drive should already be on the pi
def get_access_token(sa_file):
    creds = service_account.Credentials.from_service_account_file(sa_file, scopes=SCOPES)
    creds.refresh(Request())
    return creds.token



# reads the archive csv data
def read_archive():
    with open(ARCHIVE_FILE, 'r') as archive:
        reader = csv.reader(archive)
        data = list(reader)

    return data


# uploads the one row of information to the sheet on the cloud
def upload_row_to_sheet(row_data, spreadsheet_id, token, sheet_name="SensorData"):
    """Sends a list of values as a new row to Google Sheets over HTTP."""

    url = f"https://sheets.googleapis.com/v4/spreadsheets/{spreadsheet_id}/values/{sheet_name}!A1:append"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    params = {
        "valueInputOption": "USER_ENTERED",
        "insertDataOption": "INSERT_ROWS"
    }

    
    payload = {"values": [list(row_data)]}

    response = requests.post(url, headers=headers, params=params, json=payload, timeout=10)

    if response.status_code == 200:  # sends an error to the main if nothing uploads
        print(f"Sheet updated successfully: {payload['values']}")
    else:
        raise RuntimeError(f"Sheet upload failed ({response.status_code}): {response.text}")


def upload_jpeg_to_drive(jpeg_path, folder_id, token):
    """Uploads a JPEG to Google Drive over HTTP, keeping its existing timestamp filename."""

    if not os.path.exists(jpeg_path):
        raise FileNotFoundError(f"JPEG not found: {jpeg_path}")

    url = "https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart"  # allows for the sending of site photo and data in one request

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Keeps the exact timestamp filename already on the Pi (e.g., 2026-11-29_16-45-00.jpg)
    existing_filename = os.path.basename(jpeg_path)

    metadata = {
        "name": existing_filename,
        "parents": [folder_id]
    }

    with open(jpeg_path, "rb") as img:
        files = {
            "data": ("metadata", json.dumps(metadata), "application/json; charset=UTF-8"),
            "file": (existing_filename, img, "image/jpeg")
        }

        response = requests.post(url, headers=headers, files=files, timeout=15)  # need to look into this more its how long the program waits

    if response.status_code == 200:
        file_id = response.json().get("id")
        print(f"JPEG uploaded successfully as '{existing_filename}' (ID: {file_id})")
    else:
        raise RuntimeError(f"JPEG upload failed ({response.status_code}): {response.text}")


def cloud_sync():

    sheet_token = get_access_token(SERVICE_ACCOUNT_FILE)
    drive_token = get_drive_token()

    # Read the archive CSV
    archive_data = read_archive()

    # Find the archive row with the matching timestamp
    for row in archive_data:
        if not row or all(value.strip()== "" for value in row): # look into how the csv data ends
            break
        elif row[0] == "Timestamp":
            continue

        upload_row_to_sheet(row, SPREADSHEET_ID, sheet_token)

        jpeg_path = os.path.join(PHOTOS_LOCATION, row[0] + '.jpg')

        upload_jpeg_to_drive(jpeg_path, DRIVE_FOLDER_ID, drive_token)
        print("Cloud upload Sucess")
    return


