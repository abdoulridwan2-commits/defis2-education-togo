import pandas as pd
import streamlit as st

st.title("Adéquation formation-emploi au Togo")

df = pd.read_csv("data/processed/chomage_diplomes.csv")
st.subheader("Chômage des diplômés du supérieur")
st.line_chart(df, x="annee", y="chomage")