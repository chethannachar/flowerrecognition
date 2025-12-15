

import uvicorn
import numpy as np
from PIL import Image
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from tensorflow import keras

# ===================================================
# FASTAPI APP
# ===================================================
app = FastAPI(title="Flower Classification API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===================================================
# MODEL LOADING (SavedModel)
# ===================================================
MODEL_PATH = r"C:\Users\ADMIN\Downloads\results\flower_saved_model"

model = keras.layers.TFSMLayer(
    MODEL_PATH,
    call_endpoint="serving_default"
)

print("✔ SavedModel loaded successfully")

# ===================================================
# CONFIG
# ===================================================
IMG_SIZE = (640, 640)

CLASS_NAMES = [
    "daisy",
    "dandelion",
    "rose",
    "sunflower",
    "tulip"
]

# ===================================================
# PREDICTION ENDPOINT
# ===================================================
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        # Load & preprocess image
        image = Image.open(file.file).convert("RGB")
        image = image.resize(IMG_SIZE)

        img_array = np.asarray(image, dtype=np.float32) / 255.0
        img_array = np.expand_dims(img_array, axis=0)  # (1, 640, 640, 3)

        # Run inference
        output = model(img_array)
        predictions = list(output.values())[0].numpy()[0]

        index = int(np.argmax(predictions))
        confidence = float(predictions[index])

        return {
            "flower": CLASS_NAMES[index],
            "confidence": round(confidence, 4)
        }

    except Exception as e:
        return {"error": str(e)}

# ===================================================
# RUN SERVER
# ===================================================
if __name__ == "__main__":
    uvicorn.run(
        "python:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

