import os
import cv2
import imutils
import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

gun_cascade = cv2.CascadeClassifier(os.path.join(BASE_DIR, "cascade.xml"))
if gun_cascade.empty():
    raise SystemExit("cascade.xml load nahi hui, file ka path check karo")

pygame.mixer.init()
alarm = pygame.mixer.Sound(os.path.join(BASE_DIR, "censor-beep-1.mp3"))

camera = cv2.VideoCapture(0)
gun_exist = False

while True:
    ret, frame = camera.read()
    if not ret:
        print("Frame Not Detected")
        break

    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    guns = gun_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(100, 100))

    for (x, y, w, h) in guns:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    if len(guns) > 0 and not gun_exist:
        print("Gun Detected")
        alarm.play()
        gun_exist = True
    elif len(guns) == 0:
        gun_exist = False

    cv2.imshow("Security Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
pygame.quit()