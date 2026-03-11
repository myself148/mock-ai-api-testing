from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class ImageRequest(BaseModel):
    image_name: str
    file_type: str

@app.post("/api/predict")
def predict_image(req: ImageRequest):
    # 模拟业务逻辑：只接受 jpg 和 png
    if req.file_type not in ["jpg", "png"]:
        raise HTTPException(status_code=415, detail="Unsupported file type")
    
    # 模拟 AI 识别成功
    return {
        "status": "success",
        "objects": [{"label": "car", "confidence": 0.95}],
        "message": f"{req.image_name} analyzed successfully."
    }