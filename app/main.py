import streamlit as st
from app.recommender import MovieRecommender
import os

st.set_page_config(page_title="Movie Recommender", layout="centered")
st.title("🎬 Recommander de films (Content-based)")

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'movies_sample.csv')
rec = MovieRecommender(DATA_PATH)

st.markdown("""Cette application propose des recommandations **content-based** à partir d'un petit dataset d'exemple.
- Recherche par **titre** (trouve des films similaires)
- Recherche par **description** (donne des films proches d'une description ou d'un mood)
""")

mode = st.radio("Mode de recommandation", ("Par titre", "Par description"))

if mode == "Par titre":
    title = st.selectbox("Choisis un film (titre)", options=rec.df['title'].tolist())
    top_n = st.slider("Nombre de recommandations", 1, 10, 5)
    if st.button("Recommander"):
        results = rec.recommend_by_title(title, top_n=top_n)
        if not results:
            st.warning("Titre non trouvé.")
        else:
            for i, r in enumerate(results, start=1):
                st.markdown(f"**{i}. {r['title']}** — *{r['genres']}*\n\n{r['description']}")
else:
    query = st.text_area("Décris le film ou l'ambiance que tu veux (ex: 'film d'aventure familial, magique')", value="film d'aventure familial, magique")
    top_n = st.slider("Nombre de recommandations", 1, 10, 5)
    if st.button("Recommander"):
        results = rec.recommend_by_description(query, top_n=top_n)
        if not results:
            st.warning("Aucune recommandation trouvée.")
        else:
            for i, r in enumerate(results, start=1):
                st.markdown(f"**{i}. {r['title']}** — *{r['genres']}*\n\n{r['description']}")
