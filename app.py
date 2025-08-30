import streamlit as st
from PIL import Image
import io
from utils.vision import analyze_image
from utils.emotion import detect_emotion
from utils.caption import generate_caption
from utils.hashtags import suggest_hashtags
from utils.music import recommend_music
from utils.predictor import predict_performance

st.set_page_config(page_title="EchoMoodAi: Social Media Analyzer", layout="centered")
st.title("EchoMoodAi 😊: Social Media Analyzer & Creator")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

def resize_image(file, size=(224,224)):
    img = Image.open(file)
    img = img.convert("RGB")
    img = img.resize(size)
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    buf.seek(0)
    return buf

if uploaded_file:
    st.image(uploaded_file, use_column_width=True)
    with st.spinner('Analyzing image...'):
        try:
            resized_file = resize_image(uploaded_file)
            vision_result = analyze_image(resized_file)
            label = vision_result.get('label', 'object')
            avg_color = vision_result.get('avg_color', (128,128,128))
            description = f"A photo of {label} with dominant color RGB{avg_color}."
            # Generate a rich, upload-ready caption
            caption = generate_caption(vision_result, label)
            # Use both label and caption for emotion detection (better context)
            emotion_input = f"{label}. {caption}"
            mood, mood_label, mood_emoji = detect_emotion(emotion_input)
            hashtags = suggest_hashtags(caption, mood)
            music = recommend_music(mood)
            score = predict_performance(caption, mood)
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            st.stop()

    st.markdown(f"### 1. Detected Mood: {mood_label} {mood_emoji}")
    st.markdown(f"**Main Object:** {label}")
    st.markdown(f"**Dominant Color:** <span style='display:inline-block;width:20px;height:20px;background:rgb{avg_color};border-radius:4px;vertical-align:middle;'></span> {avg_color}", unsafe_allow_html=True)

    st.markdown("### 2. Generated Caption")
    st.text_area("Edit Caption", value=caption, height=60)

    st.markdown("### 3. Suggested Hashtags")
    hashtags_str = ' '.join(hashtags)
    st.code(hashtags_str, language=None)
    st.button("Copy Hashtags", on_click=lambda: st.session_state.update({'_copied': hashtags_str}))

    st.markdown("### 4. Music Suggestion")
    st.markdown(f"[{music['title']}]({music['url']}) <sub>({music['genre']})</sub>")

    st.markdown("### 5. Predicted Engagement Score")
    st.metric("Engagement Score", f"{score}/100")

    st.markdown("---")
    st.subheader("6. Engagement Emotion Map")
    import plotly.graph_objects as go
    moods = ['happy', 'adventurous', 'cozy', 'nostalgic', 'sad', 'realization']
    scores = [85, 80, 75, 70, 60, 65]
    fig = go.Figure([go.Bar(x=moods, y=scores, marker_color=['#facc15','#38bdf8','#a78bfa','#f472b6','#60a5fa','#fbbf24'])])
    fig.update_layout(title="Average Engagement by Mood", yaxis_title="Score")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Upload an image to get started!")