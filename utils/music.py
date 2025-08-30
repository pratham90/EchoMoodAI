# utils/music.py
# Music recommender based on mood

import random
def recommend_music(mood):
    mood_map = {
        'happy': [
            {'genre': 'Pop', 'title': 'Happy - Pharrell Williams', 'url': 'https://www.youtube.com/watch?v=ZbZSe6N_BXs'},
            {'genre': 'Pop', 'title': 'Can’t Stop the Feeling! - Justin Timberlake', 'url': 'https://www.youtube.com/watch?v=ru0K8uYEZWw'}
        ],
        'sad': [
            {'genre': 'Acoustic', 'title': 'Someone Like You - Adele', 'url': 'https://www.youtube.com/watch?v=hLQl3WQQoQ0'},
            {'genre': 'Acoustic', 'title': 'Let Her Go - Passenger', 'url': 'https://www.youtube.com/watch?v=RBumgq5yVrA'}
        ],
        'adventurous': [
            {'genre': 'EDM', 'title': 'Wake Me Up - Avicii', 'url': 'https://www.youtube.com/watch?v=IcrbM1l_BoI'},
            {'genre': 'EDM', 'title': 'Adventure of a Lifetime - Coldplay', 'url': 'https://www.youtube.com/watch?v=QtXby3twMmI'}
        ],
        'cozy': [
            {'genre': 'Lofi', 'title': 'Lofi Hip Hop Radio', 'url': 'https://www.youtube.com/watch?v=jfKfPfyJRdk'},
            {'genre': 'Lofi', 'title': 'Chillhop Essentials', 'url': 'https://www.youtube.com/watch?v=5yx6BWlEVcY'}
        ],
        'nostalgic': [
            {'genre': 'Retro', 'title': 'Take On Me - a-ha', 'url': 'https://www.youtube.com/watch?v=djV11Xbc914'},
            {'genre': 'Retro', 'title': 'Summer of 69 - Bryan Adams', 'url': 'https://www.youtube.com/watch?v=eFjjO_lhf9c'}
        ],
        'angry': [
            {'genre': 'Rock', 'title': 'Numb - Linkin Park', 'url': 'https://www.youtube.com/watch?v=kXYiU_JCYtU'},
            {'genre': 'Rock', 'title': 'In the End - Linkin Park', 'url': 'https://www.youtube.com/watch?v=eVTXPUF4Oz4'}
        ],
        'surprised': [
            {'genre': 'Pop', 'title': 'Surprise Yourself - Jack Garratt', 'url': 'https://www.youtube.com/watch?v=8nBFqQw2pHc'}
        ],
        'neutral': [
            {'genre': 'Chill', 'title': 'Chill Vibes', 'url': 'https://www.youtube.com/watch?v=5qap5aO4i9A'}
        ]
    }
    options = mood_map.get(mood, [{'genre': 'Chill', 'title': 'Chill Vibes', 'url': 'https://www.youtube.com/watch?v=5qap5aO4i9A'}])
    return random.choice(options)
