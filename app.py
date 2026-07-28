import pandas as pd
import plotly.express as px
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Formation-Emploi Togo", layout="wide")
st.title("🎓 Adéquation formation-emploi au Togo")

tabs = st.tabs([
    "Chômage diplômés",
    "Dépenses par étudiant",
    "Inscriptions",
    "Budget",
    "Indicateurs enseignement sup.",
    "Établissements 2018",
    "Formations techniques (carte)",
    "🎯 Adéquation formation-emploi",
])
with tabs[0]:
    df = pd.read_csv("data/processed/chomage_diplomes.csv")
    st.subheader("Chômage des diplômés du supérieur (% pop. active diplômée)")
    fig = px.line(df, x="annee", y="chomage", markers=True, color_discrete_sequence=["#D21034"])
    fig.update_layout(xaxis_title="Année", yaxis_title="Taux de chômage (%)", xaxis=dict(type="category"))
    st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    df = pd.read_csv("data/processed/depenses_par_etudiansts_pib.csv")
    st.subheader("Dépenses publiques par étudiant (% PIB/habitant)")
    fig = px.bar(df, x="annee", y="depenses_par_etudiants", color_discrete_sequence=["#006A4E"])
    fig.update_layout(xaxis_title="Année", yaxis_title="% du PIB/habitant", xaxis=dict(type="category"))
    st.plotly_chart(fig, use_container_width=True)

with tabs[2]:
    df = pd.read_csv("data/processed/inscription_brut.csv")
    st.subheader("Taux brut d'inscription dans l'enseignement supérieur (%)")
    fig = px.line(df, x="annee", y="inscriptions", markers=True, color_discrete_sequence=["#1A73E8"])
    fig.update_layout(xaxis_title="Année", yaxis_title="Taux brut (%)")
    st.plotly_chart(fig, use_container_width=True)

with tabs[3]:
    df = pd.read_csv("data/processed/budget_enseignement_national.csv")
    st.subheader("Budget de l'enseignement supérieur")
    choix = st.selectbox("Choisir un indicateur", df["indicateur"].unique())
    df_f = df[df["indicateur"] == choix]
    fig = px.line(df_f, x="annee", y="valeur", markers=True, color_discrete_sequence=["#FFCE00"])
    fig.update_layout(xaxis_title="Année", yaxis_title="Millions FCFA", xaxis=dict(type="category"))
    st.plotly_chart(fig, use_container_width=True)

with tabs[4]:
    df = pd.read_csv("data/processed/indicateurs_cles_ens_sup.csv")
    st.subheader("Indicateurs clés de l'enseignement supérieur")
    choix = st.selectbox("Choisir un indicateur", df["indicateur"].unique(), key="indic2")
    df_f = df[df["indicateur"] == choix]
    fig = px.line(df_f, x="annee", y="valeur", markers=True, color_discrete_sequence=["#8E44AD"])
    fig.update_layout(xaxis_title="Année", yaxis_title="Valeur", xaxis=dict(type="category"))
    st.plotly_chart(fig, use_container_width=True)

with tabs[5]:
    df = pd.read_csv("data/processed/repartition_etablissements.csv")
    st.subheader("Répartition des établissements par ville et statut (2018)")
    fig = px.bar(
        df, x="ville", y="nombre", color="statut", barmode="stack",
        color_discrete_map={"Public": "#006A4E", "Prive": "#D21034"},
    )
    fig.update_layout(xaxis_title="Ville", yaxis_title="Nombre d'établissements")
    st.plotly_chart(fig, use_container_width=True)

with tabs[6]:
    df = pd.read_csv("data/processed/formations_techniques.csv")
    st.subheader("Carte des établissements de formation technique")

    col1, col2 = st.columns(2)
    with col1:
        regions = sorted(df["region"].dropna().unique())
        regions_choisies = st.multiselect("Région", regions, default=regions)

    df_region = df[df["region"].isin(regions_choisies)]

    with col2:
        prefectures = sorted(df_region["prefecture"].dropna().unique())
        prefectures_choisies = st.multiselect("Préfecture", prefectures, default=prefectures)

    df_filtre = df_region[df_region["prefecture"].isin(prefectures_choisies)]

    st.metric("Établissements affichés", len(df_filtre))

    couleurs_regions = {
        "Maritime": "#D21034",
        "Plateaux": "#006A4E",
        "Centrale": "#FFCE00",
        "Kara": "#1A73E8",
        "Savanes": "#8E44AD",
    }

    fig = px.scatter_mapbox(
        df_filtre.dropna(subset=["latitude", "longitude"]),
        lat="latitude", lon="longitude",
        color="region",
        color_discrete_map=couleurs_regions,
        hover_name="nom_etablissement",
        hover_data=["prefecture", "niveau_forme"],
        zoom=6.3,
        center={"lat": 8.6, "lon": 1.0},
        height=550,
    )
    fig.update_layout(mapbox_style="carto-positron", margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Répartition par préfecture")
    counts = df_filtre["prefecture"].value_counts().reset_index()
    counts.columns = ["prefecture", "nombre"]
    fig2 = px.bar(counts, x="prefecture", y="nombre", color_discrete_sequence=["#006A4E"])
    st.plotly_chart(fig2, use_container_width=True)



    with tabs[7]:
        st.subheader("Croisement budget, dépense par étudiant et chômage des diplômés")
    st.info(
        "Les trois séries ne couvrent pas exactement les mêmes années. "
        "La fenêtre commune fiable pour les comparer est **2015-2018**."
    )

    budget = pd.read_csv("data/processed/budget_enseignement_national.csv")
    chomage = pd.read_csv("data/processed/chomage_diplomes.csv")
    depense = pd.read_csv("data/processed/depenses_par_etudiansts_pib.csv")

    budget_exec = budget[budget["indicateur"] == "BUDGET DE L'ENSEIGNEMENT SUPÉRIEUR EXÉCUTÉ"]
    budget_exec = budget_exec[["annee", "valeur"]].rename(columns={"valeur": "budget_execute"})

    chomage_f = chomage[["annee", "chomage"]]
    depense_f = depense[["annee", "depenses_par_etudiants"]]

    fenetre = list(range(2015, 2019))

    tableau = budget_exec[budget_exec["annee"].isin(fenetre)]
    tableau = tableau.merge(chomage_f[chomage_f["annee"].isin(fenetre)], on="annee", how="outer")
    tableau = tableau.merge(depense_f[depense_f["annee"].isin(fenetre)], on="annee", how="outer")
    tableau = tableau.sort_values("annee")

    st.dataframe(tableau, use_container_width=True, hide_index=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=tableau["annee"], y=tableau["budget_execute"], name="Budget exécuté (M FCFA)", yaxis="y1", line=dict(color="#006A4E")))
    fig.add_trace(go.Scatter(x=tableau["annee"], y=tableau["chomage"], name="Chômage diplômés (%)", yaxis="y2", line=dict(color="#D21034")))

    fig.update_layout(
        yaxis=dict(title="Budget exécuté (M FCFA)"),
        yaxis2=dict(title="Chômage (%)", overlaying="y", side="right"),
        legend=dict(orientation="h", y=1.1),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        "**Lecture :** si le budget exécuté augmente sans que le chômage des diplômés ne "
        "baisse en parallèle, c'est un signal que l'augmentation des moyens seule ne suffit "
        "pas — la répartition entre filières et la qualité de l'insertion comptent au moins "
        "autant que le volume budgétaire."
    )