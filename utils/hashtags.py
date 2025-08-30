# utils/hashtags.py
# Hashtag optimizer using spaCy/keyBERT + trending tags
from keybert import KeyBERT

def suggest_hashtags(vision_result, mood):
    try:
        text = vision_result.get('label', 'object') + ' ' + mood
        kw_model = KeyBERT()
        keywords = [k[0] for k in kw_model.extract_keywords(text, top_n=3)]
        trending = ['#trending', '#viral', '#instagood']
        hashtags = [f"#{k.replace(' ', '')}" for k in keywords] + trending
        return hashtags
    except Exception as e:
        return ['#moodai', '#photo', '#ai']
