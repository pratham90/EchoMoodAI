# utils/predictor.py
# Post performance predictor (mock ML regression)
import random

def predict_performance(vision_result, mood):
    # Placeholder: random score based on mood
    base = {'happy': 80, 'adventurous': 75, 'cozy': 70, 'nostalgic': 65, 'sad': 55}
    score = base.get(mood, 60) + random.randint(-10, 10)
    return max(0, min(100, score))
