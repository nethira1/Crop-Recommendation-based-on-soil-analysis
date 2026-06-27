import os

# We will use a dummy model since a full transfer-learning .h5 file requires heavy dataset training.
def load_model():
    # Placeholder for model loading
    # e.g., return tf.keras.models.load_model("models/disease_model/trained_model.h5")
    return "DummyModel"

def predict_disease(image_path):
    """
    Mock prediction function. In production, this would use MobileNetV2/EfficientNetB0.
    """
    filename = os.path.basename(image_path).lower()
    
    # Simple logic for demonstration purposes based on file name or random choice
    if "blast" in filename:
        return {"disease": "Leaf Blast", "confidence": 92}
    elif "spot" in filename:
        return {"disease": "Brown Spot", "confidence": 94}
    
    return {"disease": "Healthy", "confidence": 98}
