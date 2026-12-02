# -*- coding: utf-8 -*-
"""
@File: const.py
@Brief: Contains global contants
@Copyright: 2026 MIT License
"""

#Declare physical constants
WATER_DENSISTY = 1000 #kg/m^3
GRAVITY_ACCEL = 9.8 #m/s^2
ATM_PRESSURE = 101.325 #kpa
METERS_TO_INCHES = 39.37 #unitless

#Declare program constants
THRESHOLD_DEPTH = 6 #inches, depth at which pi switches to flood mode
FLOOD_INTERVAL = 0.25 #minutes, time interval between samples in flood mode
FLOOD_EXECUTION_TIME = 45 #seconds, estimated period the pi runs for to execute full program in flood mode, measured from boot to shutdown
NORMAL_INTERVAL = 0.25 #minutes, time interval between samples in normal operation
NORMAL_EXECUTION_TIME = 30 #seconds, estimated period the pi runs for to execute full program in normal operation, measured from boot to shutdown
SENSOR_HEIGHT = 0.962 #m, parallel distance between ultrasonic sensor and ground for this deployment
MINIMUM_ACCEPTABLE_DEPTH = -0.005 #inches, lowest measurement of water depth deemed within measurement tolerances
MAX_REPS = 10 #unitless, max number of repetitions allowed for while loops to prevent excessive execution time

#Declare archive locations
ARCHIVE_FILE = "/home/capstone-team-207/archive.csv" #string containing filename being used for archive memmap
PHOTOS_LOCATION = "/home/capstone-team-207/site_photos/" #string containing path to image archive

#Declare third party library locations
ULTRASONIC_LIB = "/home/capstone-team-207/external_lib/DFRobot_ultrasonic" #string containing path to ultrasonic sensor library
WITTY_PI_LIB = "/home/capstone-team-207/external_lib/Witty-Pi-4/wittypi/wittyPi.sh" #string containing path to witty pi library

#Declare IO pin names as constants
SENSOR_PWR_CTL_PIN = -1 #board number, GPIO pin used to control the power switch of the sensors

#Delcare Cloud Constants
SERVICE_ACCOUNT_FILE = '/home/capstone-team-207/keys/credentials3.json' # <-- Path to your JSON key
SPREADSHEET_ID = '1xIQMJDB5Oc9uZZc466JPSvS6HFrjw2Dbr2Vvddk2TGQ' # <-- Google Sheet ID
DRIVE_FOLDER_ID = '1pT8wSlylGHNjimuSz3z6HR-uJbF6Ihhm' # <-- Google Drive Folder ID
OAUTH_FILE = '/home/capstone-team-207/keys/credentials.json'
TOKEN_FILE = '/home/capstone-team-207/keys/token.json'
DRIVE_SCOPES = ['https://www.googleapis.com/auth/drive.file']
SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive.file'
]
