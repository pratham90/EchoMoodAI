# utils/emotion.py
# Emotion detection from vision output
from transformers import pipeline

def detect_emotion(vision_result):
    try:
        # Accept either a string (caption) or dict (legacy)
        if isinstance(vision_result, dict):
            text = vision_result.get('label', 'object')
        else:
            text = str(vision_result)
        classifier = pipeline('text-classification', model='joeddav/distilbert-base-uncased-go-emotions-student')
        result = classifier(text)[0]
        mood = result['label']
        mood_label = mood.capitalize()
        mood_emoji = {
            'happy': '😄', 'sad': '😢', 'angry': '😠', 'surprised': '😲',
            'cozy': '🧸', 'adventurous': '🏞️', 'nostalgic': '📸',
            'neutral': '🙂', 'disgust': '🤢', 'fear': '😨', 'confused': '😕',
            'amused': '😂', 'approval': '👍', 'realization': '💡', 'desire': '😍',
        }.get(mood, '🙂')
        return mood, mood_label, mood_emoji
    except Exception as e:
        return 'neutral', 'Neutral', '🙂'
