from pathlib import Path
from joblib import load
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 加载模型
model = load(Path(__file__).parent / "model.joblib")


class Features(BaseModel):
    features: list[float]


@app.post("/predict")
async def predict(features: Features):
    if len(features.features) != model.n_features_in_:
        raise HTTPException(
            status_code=400, 
            detail=f"{model.n_features_in_} features required"
        )
    pred = model.predict([features.features])[0]
    print(type(pred))
    return {"prediction": float(pred)}

# 测试数据
# X: 0.038075906433423026, 0.05068011873981862, 0.061696206518683294, 0.0218723855140367, -0.04422349842444599, -0.03482076283769895, -0.04340084565202491, -0.002592261998183278, 0.019907486170462722, -0.01764612515980379
# y: 151.0