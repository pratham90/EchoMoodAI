# utils/caption.py
# Caption generator using OpenAI/Gemini API
import os
import requests

def generate_caption(vision_result, mood):
    try:
        label = vision_result.get('label', 'something') if isinstance(vision_result, dict) else str(vision_result)
        color = vision_result.get('avg_color', None) if isinstance(vision_result, dict) else None
        color_str = f" with dominant color RGB{color}" if color else ""
        prompt = (
            f"Imagine you are a social media influencer. Write a short, catchy, and human Instagram caption for a photo of {label}{color_str}. "
            f"The mood is {mood}. Make it sound natural, fun, and relatable. Use a little story, a feeling, or a call to action. Add 1-2 relevant emojis and 1-2 hashtags. Avoid repeating words."
        )
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            headers = {'Authorization': f'Bearer {api_key}', 'Content-Type': 'application/json'}
            data = {
                "model": "gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": "You are a creative social media assistant."},
                    {"role": "user", "content": prompt}
                ],
                "max_tokens": 60,
                "temperature": 1.0
            }
            resp = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data, timeout=10)
            resp.raise_for_status()
            result = resp.json()
            return result['choices'][0]['message']['content'].strip()
        # Add Gemini API logic here if needed
        return f"{mood.capitalize()} at the {label}! #EchoMoodAi"
    except Exception as e:
        return f"{mood.capitalize()} vibes at the {label}! #EchoMoodAi"
