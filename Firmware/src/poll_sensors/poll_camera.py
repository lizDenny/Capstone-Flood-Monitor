# -*- coding: utf-8 -*-
# ~/site_photos/"timestamp".jpg
import cv2
from const import PHOTOS_LOCATION
def poll_camera(timestamp):
     #need to have OpenCV
    cam = cv2.VideoCapture(0)
    ret, image = cam.read()
    cv2.imwrite(PHOTOS_LOCATION+"/"+timestamp+".jpg",image)
    cam.release()