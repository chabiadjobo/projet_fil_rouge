from fastapi import FastAPI
from api.schemas import PredictionRequest, PredictionResponse

app = FastAPI(title="Data Science M2 API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionResponse)
def predict(data: PredictionRequest):
    # Placeholder modèle
    prediction = sum(data.features) / len(data.features)
    return {"prediction": prediction}
