import os
import pickle
import requests
import streamlit as st

TMDB_API_KEY = os.getenv("TMDB_API_KEY", "YOUR_TMDB_API_KEY_HERE")


@st.cache_resource
def load_artifacts():
  with open("movies.pkl", "rb") as f_movies:
    movies_df = pickle.load(f_movies)
  with open("similarity.pkl", "rb") as f_sim:
    sim_matrix = pickle.load(f_sim)
  return movies_df, sim_matrix


@st.cache_data(show_spinner=False)
def fetch_poster(movie_id: int) -> str:
  if not TMDB_API_KEY or TMDB_API_KEY == "YOUR_TMDB_API_KEY_HERE":
    return "https://via.placeholder.com/500x750?text=Missing+API+Key"

  url = f"https://api.themoviedb.org/3/movie/{int(movie_id)}?api_key={TMDB_API_KEY}&language=en-US"
  try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    poster_path = data.get("poster_path")
    if poster_path:
      return f"https://image.tmdb.org/t/p/w500/{poster_path.lstrip('/')}"
    return "https://via.placeholder.com/500x750?text=No+Poster"
  except requests.RequestException as exc:
    st.toast(f"Poster fetch failed for ID {movie_id}: {exc}")
    return "https://via.placeholder.com/500x750?text=Error"