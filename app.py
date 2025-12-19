import pickle
import streamlit as st
import pandas as pd
from streamlit import button
import requests

def fetch_poster(movie_title):
    try:
        url = f"http://www.omdbapi.com/?t={movie_title}&apikey=93846a2d"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get('Response') == 'True' and data.get('Poster') != 'N/A':
            return data['Poster']
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except:
        return "https://via.placeholder.com/500x750?text=No+Image"


def recommend(movie):
    movie_index = moviee[moviee['title']==movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_poster = []
    for i in movies_list:
        title = moviee.iloc[i[0]].title
        recommended_movies.append(title)
        recommended_movies_poster.append(fetch_poster(title))

    return recommended_movies,recommended_movies_poster

movies = pickle.load(open('movie.pkl', 'rb'))
moviee = movies

similarity = pickle.load(open('similarity.pkl', 'rb'))


st.title("Movie Recommendation System")

selected_movie = st.selectbox(
    'Choose a movie to recommend',
    moviee['title'].values,
)

if st.button('Recommend'):
    names,posters = recommend(selected_movie)
    col1, col2, col3, col4,col5= st.columns(5)
    with col1:
        st.header(names[0])
        st.image(posters[0])
    with col2:
        st.header(names[1])
        st.image(posters[1])
    with col3:
        st.header(names[2])
        st.image(posters[2])
    with col4:
        st.header(names[3])
        st.image(posters[3])
    with col5:
        st.header(names[4])
        st.image(posters[4])

