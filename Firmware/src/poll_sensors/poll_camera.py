# -*- coding: utf-8 -*-
# ~/site_photos/"timestamp".jpg
import cv2
def poll_camera(timestamp):
     #need to have OpenCV
    cam = cv2.VideoCapture(camera_index=0)
    ret, image = cam.read()
    cv2.imwrite('~/site_photos/'+timestamp+'.jpg',image)
    cam.release()