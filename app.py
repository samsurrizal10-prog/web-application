import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# load data
def load_data():
    df = pd.read_csv("netflix.csv")
    df = df.dropna()
    return df

df = load_data()


# title
st.write("Analisis Dasshboard Netflix")


# logo
LOGO = "logo.png"


# sidebar
st.sidebar.image(LOGO, width=200)

# konten
st.subheader("Data Preview")
st.dataframe(df.head(100))


# distribusi negara asal 
st.subheader("Distribusi negara asal")
country_counts = df["country"].value_counts().head(10)

fig1, ax1 = plt.subplots()
country_counts.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# tren tahun film release
st.subheader("Tren tahun release")

year_trend =df.groupby("release_year").size()

fig2, ax2 = plt.subplots()
year_trend.plot(kind="line", ax=ax2)
st.pyplot(fig2)


# distribusi tipe
st.subheader("Distribusi tipe film")

type_counts = df["type"].value_counts()

fig3, ax3 = plt.subplots()
type_counts.plot(kind="pie", autopct="%1.1f%%")
st.pyplot(fig3)

