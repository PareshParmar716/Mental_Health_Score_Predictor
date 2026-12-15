import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field
import numpy as np
import pandas as pd
from typing import Literal
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path


model = joblib.load("Mental_Health_Model.pkl")
frontend_dir = Path(__file__).parent / "frontend"
top_countries = [
    "Other",
    "India",
    "USA",
    "Canada",
    "Australia",
    "UK",
    "Germany",
    "Mexico",
    "Turkey",
    "France",
]


app = FastAPI(title="Paresh Mental Health Prediction API")
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# A First Pydantic model
class StudentData(BaseModel):
    Age: int = Field(..., ge=10, le=100)
    Gender: Literal["Male", "Female"]
    Country: str
    Academic_Level: Literal["Undergraduate", "Graduate", "High School"]

    Most_Used_Platform: Literal[
        "Facebook",
        "LinkedIn",
        "Instagram",
        "Snapchat",
        "Twitter",
        "YouTube",
        "TikTok",
        "LINE",
        "KakaoTalk",
        "VKontakte",
        "WhatsApp",
        "WeChat",
    ]
    Purpose_Of_Use: Literal["Networking", "Education", "Entertainment", "News"]

    Avg_Daily_Usage_Hours: float = Field(..., ge=0, le=24)
    Daily_Unlocks: int = Field(..., ge=0)
    Study_Hours: float = Field(..., ge=0, le=24)
    Physical_Activity_Hours: float = Field(..., ge=0, le=2)
    Sleep_Hours_Per_Night: float = Field(..., ge=0, le=24)

    Stress_Level: Literal["Medium", "Low", "Very High", "High"]


# Describe what we send back
class PredicationRensoponse(BaseModel):
    predication_mental_health_score: float
    # 6.77 float values


@app.get("/", response_class=FileResponse)
def greet():
    return FileResponse(frontend_dir / "index.html")


@app.post("/predict", response_model=PredicationRensoponse)
def predict(data: StudentData):

    country_group = data.Country if data.Country in top_countries else "Other"

    input_row = pd.DataFrame(
        [
            {
                "Age": data.Age,
                "Gender": data.Gender,
                "Country": data.Country,
                "Academic_Level": data.Academic_Level,
                "Most_Used_Platform": data.Most_Used_Platform,
                "Purpose_Of_Use": data.Purpose_Of_Use,
                "Avg_Daily_Usage_Hours": data.Avg_Daily_Usage_Hours,
                "Daily_Unlocks": data.Daily_Unlocks,
                "Study_Hours": data.Study_Hours,
                "Physical_Activity_Hours": data.Physical_Activity_Hours,
                "Sleep_Hours_Per_Night": data.Sleep_Hours_Per_Night,
                "Stress_Level": data.Stress_Level,
                "Group_Country": country_group,
            }
        ]
    )

    prediction = model.predict(input_row)[0]  # 6.788

    return PredicationRensoponse(
        predication_mental_health_score=round(float(prediction))
    )
