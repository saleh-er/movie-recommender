# Recommandation de films (Content-based) - Scaffold

Petit projet de recommandation de films basé sur le contenu (genres + description).
Construit pour être simple à ouvrir dans VS Code et à exécuter localement.

## Lancer le projet
1. Ouvre le dossier dans VS Code
2. Crée un environnement virtuel Python 3.8+
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # ou .venv\Scripts\activate sur Windows
   pip install -r requirements.txt
   ```
3. Lance Streamlit :
   ```bash
   streamlit run app/main.py
   ```

## Fichiers
- `data/movies_sample.csv` : dataset d'exemple (5 films)
- `app/recommender.py` : logique de recommandations (TF-IDF + Cosine simil.)
- `app/main.py` : interface Streamlit
- `requirements.txt` : dépendances

## Améliorations possibles
- Utiliser un dataset complet (ex: MovieLens)
- Ajouter un index FAISS pour la scalabilité
- Ajouter filtrage par année, note, popularité
- Remplacer TF-IDF par embeddings (SentenceTransformers) pour de meilleures recommandations
