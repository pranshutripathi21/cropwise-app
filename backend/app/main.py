from fastapi import FastAPI

app = FastAPI(title="CropWise API")

@app.get("/")
def root():
    return {"message": "Welcome to CropWise API"}

@app.get("/readings/latest")
def get_latest_readings():
    return {
        "temperature": 28,
        "humidity": 65,
        "soil_moisture": 40,
        "ph": 6.5,
        "timestamp": "2025-09-17T10:00:00"
    }

@app.get("/stats/overview")
def get_overview_stats():
    return {
        "avg_temp": 27,
        "avg_humidity": 62,
        "avg_soil_moisture": 42,
        "avg_ph": 6.4
    }

@app.get("/prediction")
def get_prediction():
    return {
        "next_crop": "Wheat",
        "confidence": "85%"
    }
