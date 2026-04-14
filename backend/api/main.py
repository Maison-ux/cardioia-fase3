from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import tensorflow as tf

app = FastAPI()

# CORS (permite frontend acessar backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# carregar modelo
model = tf.keras.models.load_model("models/model.h5")

class InputData(BaseModel):
    data: list

@app.post("/predict")
def predict(input_data: InputData):
    try:
        if len(input_data.data) != 187:
            return {
                "error": f"Esperado 187 valores, recebido {len(input_data.data)}"
            }

        data = np.array(input_data.data).reshape(1, -1)
        prediction = model.predict(data)

        return {
            "prediction": prediction.tolist()
        }

    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def root():
    return {"status": "API rodando"}