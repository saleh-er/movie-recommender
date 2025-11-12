import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

class MovieRecommender:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path)
        # create a combined field for content (genres + description + title)
        self.df['content'] = (self.df['title'].fillna('') + ' ' + 
                              self.df['genres'].fillna('') + ' ' + 
                              self.df['description'].fillna(''))
        self.tfidf = TfidfVectorizer(stop_words='english', max_df=0.8)
        self.tfidf_matrix = self.tfidf.fit_transform(self.df['content'])
        # compute cosine similarity matrix
        self.cosine_sim = linear_kernel(self.tfidf_matrix, self.tfidf_matrix)
        # map indices
        self.indices = pd.Series(self.df.index, index=self.df['title']).drop_duplicates()

    def recommend_by_title(self, title: str, top_n: int = 5):
        # handle miss / not found
        if title not in self.indices:
            return []
        idx = int(self.indices[title])
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1: top_n+1]  # skip the same movie
        movie_indices = [i[0] for i in sim_scores]
        return self.df.iloc[movie_indices][['title', 'genres', 'description']].to_dict(orient='records')

    def recommend_by_description(self, text: str, top_n: int = 5):
        # create tfidf vector for the query and compute similarity
        query_vec = self.tfidf.transform([text])
        sims = linear_kernel(query_vec, self.tfidf_matrix).flatten()
        top_idx = sims.argsort()[::-1][:top_n]
        return self.df.iloc[top_idx][['title', 'genres', 'description']].to_dict(orient='records')
