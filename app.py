from fastapi import FastAPI, UploadFile
import pandas as pd
from utils import run_inference

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API running"}

@app.post("/predict")
async def predict(file: UploadFile):
    try:
        df = pd.read_csv(file.file)
        result = run_inference(df)
        return result
    except Exception as e:
        return {"error": str(e)}