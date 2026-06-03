import streamlit as st
import pickle
import pandas as pd
import requests

# -----------------------------
# CONFIG
# -----------------------------
API_KEY = "f1ef7af240255c39e0b4699b3044dd22"
POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500/"
FALLBACK_IMAGE = "https://via.placeholder.com/500x750?text=No+Image"

# -----------------------------
# Fetch poster (cached)
# -----------------------------
@st.cache_data
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return POSTER_BASE_URL + poster_path
        else:
            return FALLBACK_IMAGE

    except requests.exceptions.RequestException:
        return FALLBACK_IMAGE


# -----------------------------
# Recommend function
# -----------------------------
def recommend(movie):
    if movie not in movies['title'].values:
        return [], []

    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


# -----------------------------
# Load data (cached)
# -----------------------------
@st.cache_data
def load_data():
    movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
    movies_df = pd.DataFrame(movies_dict)
    similarity_matrix = pickle.load(open('similarity.pkl', 'rb'))
    return movies_df, similarity_matrix


movies, similarity = load_data()

# -----------------------------
# UI
# -----------------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

st.title("🎬 Movie Recommender System")
st.markdown("Get movie recommendations instantly 🍿")

selected_movie = st.selectbox(
    "Select a movie:",
    movies['title'].values
)

if st.button("Recommend 🎯"):

    with st.spinner("Finding best movies for you..."):
        names, posters = recommend(selected_movie)

    if names:
        cols = st.columns(5)

        for i in range(5):
            with cols[i]:
                st.image(posters[i])
                st.markdown(f"**{names[i]}**")
    else:
        st.warning("Movie not found!")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")