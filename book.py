import numpy as np
import pandas as pd
import ast
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def prepare_data():
    movies = pd.read_csv("tmdb_5000_movies.csv")
    credits = pd.read_csv("tmdb_5000_credits.csv")

    movies = movies.merge(credits, on="title")

    movies = movies[['id','title','overview','genres','keywords','cast','crew','runtime']]

    def length(runtime):
        if runtime < 30:
            return 'very short length'
        elif runtime < 60:
            return 'short length'
        elif runtime < 90:
            return 'medium length'
        elif runtime < 120:
            return 'long'
        else:
            return 'verylong'
    movies['runtime'] = movies['runtime'].apply(length)

    movies.dropna(inplace=True)

    def convert(obj):
        l = []
        for i in ast.literal_eval(obj):
            l.append(i['name'])
        return l

    movies['genres'] = movies['genres'].apply(convert)
    movies['keywords'] = movies['keywords'].apply(convert)

    def cst(x):
        l = []
        c = 0
        for i in ast.literal_eval(x):
            if c == 3:
                break
            c += 1
            l.append(i['name'])
        return l

    movies['cast'] = movies['cast'].apply(cst)

    def dr(x):
        for i in ast.literal_eval(x):
            if i['job'] == "Director":
                return i['name']
        return ""

    movies['Director'] = movies['crew'].apply(dr)
    movies['Director'] = movies['Director'].apply(lambda x: x.replace(" ", "") if isinstance(x, str) else "")

    movies['overview'] = movies['overview'].apply(lambda x: x.split() if isinstance(x, str) else [])

    for col in ['genres', 'keywords', 'cast']:
        movies[col] = movies[col].apply(lambda x: [i.replace(" ", "") for i in x])

    movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast']

    newdf = movies[['id', 'title', 'tags']].copy()

    newdf.loc[:, 'tags'] = newdf['tags'].apply(lambda x: " ".join(x))
    newdf.loc[:, 'tags'] = newdf['tags'].apply(lambda x: x.lower())

    ps = PorterStemmer()
    def stemming(x):
        l = []
        for i in x.split():
            l.append(ps.stem(i))
        return " ".join(l)

    newdf.loc[:, 'tags'] = newdf['tags'].apply(stemming)

    cv = CountVectorizer(max_features=5000, stop_words="english")
    vectors = cv.fit_transform(newdf['tags']).toarray()
    similarity = cosine_similarity(vectors)

    return newdf, similarity

def recommend(movie, newdf, similarity):
    idx = newdf[newdf['title'] == movie].index[0]
    dist = similarity[idx]
    movies_list = sorted(list(enumerate(dist)), reverse=True, key=lambda x: x[1])[1:6]
    result = []
    for i in movies_list:
        result.append(newdf.iloc[i[0]].title)
    return result

if __name__ == "__main__":
    newdf, similarity = prepare_data()
    print(recommend("Batman Begins", newdf, similarity))
