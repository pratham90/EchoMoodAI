# EchoMoodAi: Emotion-Driven Social Media Analyzer & Creator

EchoMoodAi is a hackathon-ready, full-stack AI app that analyzes uploaded images to detect mood, generate personalized captions, suggest hashtags, recommend music, and predict social media engagement—all in a single Streamlit dashboard.

## Features
- **Image Upload & Analysis**: Upload any image for instant analysis.
- **Vision AI**: Detects objects and dominant colors using Hugging Face ViT.
- **Emotion Detection**: Uses GoEmotions (DistilBERT) and fallback rules for accurate mood detection.
- **AI Caption Generator**: Creates engaging captions with OpenAI/Gemini.
- **Hashtag Suggestion**: Extracts relevant hashtags using KeyBERT/spaCy.
- **Music Recommendation**: Suggests mood-matching music tracks.
- **Engagement Prediction**: Predicts likes, shares, and comments with a rule-based model and visualizes results with Plotly.
- **All-in-One Dashboard**: Clean, fast, and robust Streamlit UI for demo and real use.

## Quick Start
1. **Clone the repo**
   ```bash
   git clone <your-repo-url>
   cd EchoMoodAi
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the app**
   ```bash
   streamlit run app.py
   ```

## File Structure
- `app.py` — Main Streamlit app
- `utils/vision.py` — Image analysis (ViT)
- `utils/emotion.py` — Mood detection (GoEmotions)
- `utils/caption.py` — Caption generation
- `utils/hashtags.py` — Hashtag extraction
- `utils/music.py` — Music recommendation
- `utils/predictor.py` — Engagement prediction

## Requirements
- Python 3.8+
- Streamlit
- Transformers (Hugging Face)
- torch
- Pillow
- plotly
- openai (or Gemini)
- keybert, spacy

## Credits
- Built by Prathamesh for hackathons and social media creators.
- AI models: Hugging Face, Google, OpenAI, spaCy, KeyBERT.

## License
MIT
