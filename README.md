# Welcome to GitHub Desktop!

This is your README. READMEs are where you can communicate what your project is and how to use it.

Write your name on line 6, save it, and then head back to GitHub Desktop.
import matplotlib
# matplotlib.use('TkAgg')
import matplotlib.pyplot as plt 
import cv2 as cv 
import face_recognition as fr
import joblib
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import pygame
import io
import time
import pyttsx3

engine = pyttsx3.init()

model_filename = "knn_model.pkl"
knn_model = joblib.load(model_filename)
print("Model loaded successfully")

def speak(text, lang="en"):
    # Metni sese dönüştür ve bellekte tut
    tts = gTTS(text, lang=lang, slow=False)
    mp3_fp = io.BytesIO()
    tts.write_to_fp(mp3_fp)
    mp3_fp.seek(0)  # Başlangıca dön
    
    # Pygame ile sesi çal
    pygame.mixer.init()
    pygame.mixer.music.load(mp3_fp, "mp3")
    pygame.mixer.music.play()
    
    # Ses çalma bitene kadar bekle
    while pygame.mixer.music.get_busy():
        continue
def speak2(text, lang="en"):
    engine.say(text)
    engine.runAndWait()
    

def show_image(image, x=10, y=8, bgr=False):
    plt.figure(figsize=(x, y))

    if len(image.shape) == 2:
        plt.imshow(image, cmap='gray')
    elif len(image.shape) == 3:
        if bgr:
            image = cv.cvtColor(image, cv.COLOR_BGR2RGB)
        plt.imshow(image)

    plt.xticks([])
    plt.yticks([])
    plt.show()

def realtime_face_recognition(knn_model):
    # Open the webcam (camera index 0)
    video_capture = cv.VideoCapture(0)

    if not video_capture.isOpened():
        print("Unable to access the camera")
        return

    print("Press 'q' to quit the application.")

    while True:
        # Capture frame-by-frame
        ret, frame = video_capture.read()

        if not ret:
            print("Failed to grab frame")
            break

        # Convert the frame from BGR to RGB (face_recognition uses RGB)
        rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

        # Find all face locations and face encodings in the current frame
        face_locations = fr.face_locations(rgb_frame)
        face_encodings = fr.face_encodings(rgb_frame, face_locations)

        names = []

        # Iterate over each detected face
        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            # Perform KNN prediction
            matches = knn_model.kneighbors([face_encoding], n_neighbors=1)
            name = knn_model.predict([face_encoding])[0] if matches[0][0][0] < 0.5 else "Unknown"

            # Draw a rectangle around the face
            cv.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

            # Display the name below the face
            text_position = (left, bottom + 20)
            font_scale = frame.shape[1] / 700.0
            cv.putText(frame, name, text_position, cv.FONT_HERSHEY_DUPLEX, font_scale, (0, 255, 0), 2)
            names.append(name)

        # Display the resulting frame
        cv.imshow('Realtime Face Recognition', frame)
        time.sleep(2.5)
        for name in names:
           if name != "Unknown":
               speak(name, 'tr')
           else:
               speak('Unknown', 'en')

        # Exit the loop when 'q' is pressed
        if cv.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the webcam and close all OpenCV windows
    # video_capture.release()
    cv.destroyAllWindows()

# Call the function to start real-time face recognition
