import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import cv2 as cv 
import os
import face_recognition as fr
from sklearn import neighbors

df = pd.DataFrame(data={
    "id": ["ender1.jpg", "ender2.jpg", "ender3.jpg","ender5.jpeg", "ender6.jpeg","ender9.jpeg", "ender10.jpeg", "ender11.jpeg","ender12.jpeg", "ender13.jpeg", "ender7.jpeg", "ender4.jpg", "ender8.jpeg", "gun1.jpeg", "gun2.jpeg", "gun3.jpeg", "gun4.jpeg", "gun5.jpeg", "gun6.jpeg",  "gun9.jpeg", "gun10.jpeg", "gun11.jpeg","gun7.jpeg", "gun8.jpeg", "met1.jpeg", "met2.jpeg", "met3.jpeg", "met4.jpeg", "met5.jpeg", "met6.jpeg", "met7.jpeg", "met8.jpeg", "mel1.jpeg", "mel2.jpeg", "mel3.jpeg", "mel4.jpeg", "mel5.jpeg", "mel6.jpeg", "mel7.jpeg", "mel8.jpeg", "mel9.jpeg" ],
    "label": ["Ender", "Ender", "Ender","Ender", "Ender","Ender", "Ender", "Ender","Ender", "Ender", "Ender", "Ender", "Ender", "Guney", "Guney", "Guney", "Guney", "Guney", "Guney", "Guney", "Guney","Guney", "Guney", "Guney", "Metin", "Metin", "Metin", "Metin", "Metin", "Metin", "Metin", "Metin", "Melik", "Melik", "Melik", "Melik", "Melik", "Melik", "Melik", "Melik", "Melik"]
})

def encode_images(df):
    dir = './images'
    face_encodings_list = []
    labels_list = []
    for path, label in df.values:
        img_path = os.path.join(dir, label, path)
        image = fr.load_image_file(img_path)
        face_encodings = fr.face_encodings(image)

        if face_encodings:
            face_encoding = face_encodings[0]
            face_encodings_list.append(face_encoding)
            labels_list.append(label)
    return face_encodings_list, labels_list

x_train, y_train = encode_images(df)

knn_model =  neighbors.KNeighborsClassifier(n_neighbors=3, algorithm='ball_tree', weights='distance')

knn_model.fit(x_train, y_train)

import joblib

# Save the trained KNN model to a file
model_filename = "knn_model.pkl"
joblib.dump(knn_model, model_filename)
print(f"Model saved to {model_filename}")