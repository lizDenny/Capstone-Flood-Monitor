"""
@File: archive_data.py
@Brief: Appends the timestamp, average_depth, depth_error, and site_photo to a csv stored on the SD card
@Inputs: average depth in inches, depth error in inches, site photo, timestamp string, and flood flag bool
@Copyright: 2026 MIT License
"""

# Third Party Modules
import csv

# Local Modules
from const import ARCHIVE_FILE

def archive_data(timestamp, avg_depth, depth_error, flood_flag):
    with open(ARCHIVE_FILE, 'a', newline='') as archive:
        writer = csv.writer(archive)
        writer.writerow([timestamp, avg_depth, depth_error, flood_flag])