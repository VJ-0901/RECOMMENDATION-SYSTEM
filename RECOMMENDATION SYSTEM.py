import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = {
    'title': [
        'Avengers', 'Iron Man', 'Captain America',
        'Batman', 'Superman', 'Spiderman',
        'Titanic', 'Notebook', 'Inception'
    ],
    'genre': [
        'action hero marvel', 'action hero marvel', 'action hero marvel',
        'action hero dc', 'action hero dc', 'action hero marvel',
        'romance drama', 'romance drama', 'sci-fi thriller'
    ]
}
df = pd.DataFrame(data)

df['title_lower'] = df['title'].str.lower()

cv = CountVectorizer()
matrix = cv.fit_transform(df['genre'])

similarity = cosine_similarity(matrix)

def recommend(movie_name):
    movie_name = movie_name.lower().strip()   

    if movie_name not in df['title_lower'].values:
        print("\nMovie not found!")
        print("\nAvailable movies:")
        print(", ".join(df['title']))
        return

    movie_index = df[df['title_lower'] == movie_name].index[0]

    scores = list(enumerate(similarity[movie_index]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nRecommendations for {movie_name.title()}:")

    count = 0
    for i in sorted_scores:
        index = i[0]

        # skip same movie
        if df.iloc[index].title_lower == movie_name:
            continue

        print( df.iloc[index].title)
        count += 1

        if count == 3:
            break
while True:
    movie = input("\nEnter movie name (or 'exit'): ")

    if movie.lower() == "exit":
        print("Exiting...")
        break

    recommend(movie)