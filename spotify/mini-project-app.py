import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# load data
def load_data():
    df = pd.read_csv("spotify.csv")
    df = df.dropna()
    return df

df = load_data()


# title
st.write("Spotify Data Dasbhoard ")

# logo
LOGO = "logo.png"

# sidebar
st.sidebar.image(LOGO, width=200)

# filter
type_filter =st.sidebar.selectbox


# preview data 10 rows
st.subheader("Data Preview")
st.dataframe(df.head(10))


# distribusi top 10 artist
st.subheader("Distribusi negara asal")
country_counts = df["country"].value_counts().head(10)


# proporsi lagu explicit vs non explicit


# history popularity


# top 10 genree
