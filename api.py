

from fastapi import FastAPI

import joblib

import numpy as np

import mysql.connector

# Load model

model = joblib.load("iris_model.pkl")

# Connect to MySQL (XAMPP)

db = mysql.connector.connect(

 host="localhost",

 user="root", # default XAMPP user

 password="", # leave blank unless you set one

 database="ml_logs"

)

cursor = db.cursor()

# Create table for predictions

cursor.execute("""

CREATE TABLE IF NOT EXISTS predictions (

 id INT AUTO_INCREMENT PRIMARY KEY,

 feature1 FLOAT,

 feature2 FLOAT,

 feature3 FLOAT,

 feature4 FLOAT,

 predicted_class INT

)

""")

app = FastAPI()

@app.get("/")

def home():

 return {"message": "Iris ML API is running with MySQL logging"}

@app.post("/predict")

def predict(features: list[float]):

 prediction = model.predict([np.array(features)])

 pred_class = int(prediction[0])

 # Save to MySQL

 cursor.execute("INSERT INTO predictions (feature1, feature2, feature3, feature4, 

predicted_class) VALUES (%s, %s, %s, %s, %s)",

 (features[0], features[1], features[2], features[3], pred_class)

 )

 db.commit()

 return {"prediction": pred_class}
