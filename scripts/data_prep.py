import pandas as pd

df = pd.read_csv("data/raw/chomage_diplomes.csv")
# print(df.head())
# print(df.columns)

df = df[["date", "value"]]
df = df.rename(columns={"date": "annee", "value": "chomage"})
df = df.dropna(subset=["chomage"])
print(df)
df.to_csv("data/processed/chomage_diplomes.csv", index=False)

df2 = pd.read_csv("data/raw/depenses_par_etudiants_pib.csv")
df2 = df2[["date", "value"]]
df2 = df2.rename(columns={"date": "annee", "value": "depenses_par_etudiants"})
df2 = df2.dropna(subset=["depenses_par_etudiants"])
print(df2)
df2.to_csv("data/processed/depenses_par_etudiansts_pib.csv", index=False)

df3 = pd.read_csv("data/raw/inscription_brut.csv")
df3 = df3[["date", "value"]]
df3 = df3.rename(columns={"date": "annee", "value": "inscriptions"})
df3 = df3.dropna(subset=["inscriptions"])
print(df3)
df3.to_csv("data/processed/inscription_brut.csv", index=False)

df4 = pd.read_csv("data/raw/budget_enseignement_national.csv")
df4 = df4[["libellés", "Date", "Value"]]
df4 = df4.rename(columns={"libellés": "indicateur", "Date": "annee", "Value": "valeur"})
df4 = df4.dropna(subset=["valeur"])
print(df4)
df4.to_csv("data/processed/budget_enseignement_national.csv", index=False)

df5 = pd.read_csv("data/raw/indicateurs_cles_ens_sup.csv")
df5 = df5[["indicateur", "Date", "Value"]]
df5 = df5.rename(columns={"Date": "annee", "Value": "valeur"})
df5 = df5.dropna(subset=["valeur"])
print(df5["indicateur"].unique())
df5.to_csv("data/processed/indicateurs_cles_ens_sup.csv", index=False)


df6 = pd.read_csv("data/raw/repartition_etablissements.csv")
df6 = df6[["villes", "type", "statut", "Date", "Value"]]
df6 = df6.rename(columns={"villes": "ville", "type": "type_etablissement", "Date": "annee", "Value": "nombre"})
df6 = df6[df6["type_etablissement"] != "Total"]
df6 = df6[df6["ville"] != "TOTAL"]
print(df6)
df6.to_csv("data/processed/repartition_etablissements.csv", index=False)

df7 = pd.read_csv("data/raw/formations_techniques.csv")

coords = df7["geometry"].str.extract(r"POINT \(([-\d\.]+) ([-\d\.]+)\)")
df7["longitude"] = pd.to_numeric(coords[0], errors="coerce")
df7["latitude"] = pd.to_numeric(coords[1], errors="coerce")

df7 = df7.rename(columns={
    "region_nom_bdd": "region",
    "prefecture_nom_bdd": "prefecture",
    "etab_nom": "nom_etablissement",
    "etablissement_categorie": "niveau_forme",
})

df7 = df7[["nom_etablissement", "region", "prefecture", "niveau_forme", "latitude", "longitude"]]
print(df7.head(10))
print("Géolocalisés :", df7["latitude"].notna().sum(), "/", len(df7))
df7.to_csv("data/processed/formations_techniques.csv", index=False)