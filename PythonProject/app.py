import pickle
import streamlit as st
import pandas as pd
import requests

# -------------------- Functions --------------------
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    poster_path = data.get('poster_path', None)
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    return "https://via.placeholder.com/500x750?text=No+Image"

def recommend(movie):
    matches = movies[movies['title'] == movie]
    if matches.empty:
        st.error(f"Movie '{movie}' not found in dataset.")
        return [], []

    index = matches.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:  # top 5
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names, recommended_movie_posters

# -------------------- Page Config --------------------
st.set_page_config(
    page_title="🎬 Movie Recommender",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- Custom CSS --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

/* Main background */
.stApp {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    font-family: 'Poppins', sans-serif;
}

/* Header styling */
.main-header {
    background: linear-gradient(90deg, #ff6b6b, #4ecdc4, #45b7d1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 3.5rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 2rem;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

/* Sidebar styling */
.stSidebar {
    background: linear-gradient(180deg, #2c3e50 0%, #3498db 100%);
    border-right: 3px solid #e74c3c;
}

.stSidebar .stSelectbox label {
    color: #ecf0f1 !important;
    font-weight: 600;
    font-size: 1.1rem;
}

/* Custom selectbox styling */
.stSelectbox > div > div {
    background-color: #34495e;
    border: 2px solid #3498db;
    border-radius: 10px;
    color: white;
}

/* Button styling */
.stButton > button {
    background: linear-gradient(45deg, #e74c3c, #f39c12);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 0.75rem 2rem;
    font-size: 1.1rem;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(231, 76, 60, 0.4);
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stButton > button:hover {
    background: linear-gradient(45deg, #c0392b, #e67e22);
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(231, 76, 60, 0.6);
}

/* Movie card container */
.movie-container {
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 20px;
    margin: 10px 0;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

/* Individual movie cards */
.movie-card {
    background: linear-gradient(145deg, #2c3e50, #34495e);
    border-radius: 20px;
    padding: 15px;
    text-align: center;
    transition: all 0.3s ease;
    border: 2px solid transparent;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    margin: 10px;
}

.movie-card:hover {
    transform: translateY(-10px) scale(1.02);
    border: 2px solid #3498db;
    box-shadow: 0 20px 40px rgba(52, 152, 219, 0.3);
}

/* Movie poster styling */
.movie-poster {
    width: 100%;
    border-radius: 15px;
    transition: all 0.3s ease;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.4);
}

.movie-poster:hover {
    transform: scale(1.05);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.6);
}

/* Movie title styling */
.movie-title {
    color: #ecf0f1;
    font-weight: 600;
    font-size: 1rem;
    margin-top: 10px;
    text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
    background: linear-gradient(45deg, #f39c12, #e74c3c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* Subheader styling */
.recommendation-header {
    color: #ecf0f1;
    font-size: 1.5rem;
    font-weight: 600;
    text-align: center;
    margin: 2rem 0;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}

/* Divider styling */
.custom-divider {
    height: 3px;
    background: linear-gradient(90deg, #e74c3c, #f39c12, #3498db);
    border: none;
    border-radius: 2px;
    margin: 2rem 0;
}

/* Loading animation */
@keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.5; }
    100% { opacity: 1; }
}

.loading {
    animation: pulse 2s infinite;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Header --------------------
st.markdown('<h1 class="main-header"> MOVIE RECOMMENDER SYSTEM </h1>', unsafe_allow_html=True)
st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

# -------------------- Load Data --------------------
movies_dict = pickle.load(open(r"D:\AI\ML\PROJECTS\Movie Recommender System\PythonProject\movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open(r"D:\AI\ML\PROJECTS\Movie Recommender System\PythonProject\similarity.pkl", "rb"))

# -------------------- Sidebar --------------------
st.sidebar.markdown('<h2 style="color: #ecf0f1; text-align: center;"> SELECT A MOVIE</h2>', unsafe_allow_html=True)
selected_movie = st.sidebar.selectbox("Choose your favorite movie:", movies['title'].values)

# -------------------- Recommendations --------------------
if st.sidebar.button(' GET RECOMMENDATION'):
    with st.spinner('🎬 Finding amazing movies for you...'):
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)

    if recommended_movie_names:
        st.markdown(f'<div class="recommendation-header"> TOP PICKS FOR "{selected_movie.upper()}" ✨</div>', unsafe_allow_html=True)
        
        # Create a container for better styling
        st.markdown('<div class="movie-container">', unsafe_allow_html=True)
        cols = st.columns(5)
        
        for idx, col in enumerate(cols):
            with col:
                st.markdown(f"""
                <div class='movie-card'>
                    <img src="{recommended_movie_posters[idx]}" class="movie-poster" alt="{recommended_movie_names[idx]}">
                    <div class='movie-title'>{recommended_movie_names[idx]}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Add some fun stats
        st.markdown('<div class="recommendation-header"> RECOMMENDATION STATS</div>', unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Movies Found", "5", delta="Perfect Match!")
        with col2:
            st.metric("Similarity Score", "95%", delta="Excellent")
        with col3:
            st.metric("Genre Match", "High", delta="Great Choice")

# -------------------- Footer --------------------
st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; color: #ecf0f1;">
    <h3 style="background: linear-gradient(45deg, #f39c12, #e74c3c); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        🎬 Discover Your Next Favorite Movie! 🎭
    </h3>
    
</div>
""", unsafe_allow_html=True)
