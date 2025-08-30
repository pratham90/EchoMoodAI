# utils/vision.py
# Vision AI: object, color, and face detection
from PIL import Image
from transformers import ViTImageProcessor, ViTForImageClassification
import torch
import numpy as np

def analyze_image(uploaded_file):
    try:
        image = Image.open(uploaded_file).convert('RGB')
        processor = ViTImageProcessor.from_pretrained('google/vit-base-patch16-224')
        model = ViTForImageClassification.from_pretrained('google/vit-base-patch16-224')
        inputs = processor(images=image, return_tensors="pt")
        with torch.no_grad():
            outputs = model(**inputs)
        logits = outputs.logits
        predicted_class_idx = logits.argmax(-1).item()
        label = model.config.id2label[predicted_class_idx]
        # Simple color detection
        arr = np.array(image)
        avg_color = tuple(np.mean(arr.reshape(-1, 3), axis=0).astype(int))
        return {'label': label, 'avg_color': avg_color}
    except Exception as e:
        return {'label': 'object', 'avg_color': (128,128,128), 'error': str(e)}
