from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os

app = FastAPI(title="CSR Auto-Assigner API")

# Enable CORS for web client access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Trained model path
MODEL_PATH = "csr_model.pkl"

# Load model
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print(f"Model loaded from {MODEL_PATH}")
else:
    model = None
    print(f"Warning: {MODEL_PATH} not found. Prediction will not work.")

class CSRRequest(BaseModel):
    requester_name: str
    requester_dept: str
    title: str
    content: str

class CSRResponse(BaseModel):
    recommended_operator: str

@app.post("/predict", response_model=CSRResponse)
async def predict_operator(request: CSRRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded. Please train the model first.")
    
    # 텍스트 합치기 (학습 시와 동일한 전처리 방식)
    combined_text = f"{request.requester_dept} {request.title} {request.content}"
    
    # 예측
    try:
        prediction = model.predict([combined_text])[0]
        return CSRResponse(recommended_operator=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "CSR Auto-Assigner API is running."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
