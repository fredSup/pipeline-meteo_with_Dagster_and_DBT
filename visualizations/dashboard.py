import streamlit as st
import pandas as pd
import snowflake.connector
import plotly.express as px
import os
import numpy as np

from dotenv import load_dotenv
import os

load_dotenv()  # Charge les variables depuis .env


# --- Connexion à Snowflake ---
conn = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema="PUBLIC_PUBLIC", 
    role=os.getenv("SNOWFLAKE_ROLE"),
)

# --- Requête SQL sur le modèle dbt (vue MART_WEATHER_DAILY) ---
query = """
    SELECT 
        CITY,
        date_obs AS date,
        temperature_moyenne AS temperature,
        humidite_moyenne AS humidity
    FROM MART_WEATHER_DAILY
    ORDER BY date_obs;
"""

# --- Chargement des données ---
df = pd.read_sql(query, conn)

# Harmoniser les noms de colonnes
df.columns = [col.lower() for col in df.columns]

# --- Nettoyage : formatage de la date ---
df["date"] = pd.to_datetime(df["date"]).dt.date
df = df.sort_values(by="date")

# --- Interface Streamlit ---
st.title("🌦️ Dashboard Météo - Données Agrégées")

# --- Filtres ---
# Sélection des villes
city_options = df["city"].unique()
selected_cities = st.multiselect("Choisissez une ou plusieurs villes :", city_options, default=city_options)

# Sélection plage de dates
min_date, max_date = df["date"].min(), df["date"].max()
start_date, end_date = st.date_input(
    "Sélectionnez la période :",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# --- Filtrage du DataFrame ---
filtered_df = df[
    (df["city"].isin(selected_cities)) &
    (df["date"] >= start_date) &
    (df["date"] <= end_date)
]



# --- Indicateurs (KPI) ---
if not filtered_df.empty:
    temp_moy = round(filtered_df["temperature"].mean(), 2)
    humid_moy = round(filtered_df["humidity"].mean(), 2)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🌡️ Température moyenne", f"{temp_moy} °C")

    with col2:
        st.metric("💧 Humidité moyenne", f"{humid_moy} %")


# --- Affichage des graphes ---
if filtered_df.empty:
    st.warning("Aucune donnée pour les filtres sélectionnés.")
    st.dataframe(df.tail(10))  # Aperçu en debug
else:
    # Évolution température
    fig_temp = px.line(
        filtered_df,
        x="date",
        y="temperature",
        color="city",
        title="🌡️ Température moyenne par jour",
        markers=True
    )
    st.plotly_chart(fig_temp)

    # Évolution humidité
    fig_hum = px.line(
        filtered_df,
        x="date",
        y="humidity",
        color="city",
        title="💧 Humidité moyenne par jour",
        markers=True
    )
    st.plotly_chart(fig_hum)

""""""""""""""""""""""""""""""""""""""""""""""Graphique"""""""""""""""""""""""""""""""""""""""""""""

# Charger les modèles dbt
query_comparison = "SELECT * FROM MART_WEATHER_CITY_COMPARISON;"
query_yearly = "SELECT * FROM MART_WEATHER_YEARLY;"  # ou le nom réel si différent

df_comparison = pd.read_sql(query_comparison, conn)
df_yearly = pd.read_sql(query_yearly, conn)

conn.close()


st.title("🌡️ Écart de température entre villes")

# Filtrer par paire de villes
cities = df_comparison[["CITY_1", "CITY_2"]].drop_duplicates()
cities["PAIRE"] = cities["CITY_1"] + " vs " + cities["CITY_2"]
selected_pair = st.selectbox("Choisissez une paire de villes :", cities["PAIRE"])

ville1, ville2 = selected_pair.split(" vs ")
filtered_comparison = df_comparison[
    (df_comparison["CITY_1"] == ville1) & (df_comparison["CITY_2"] == ville2)
]

# Ajouter une colonne de couleur en fonction du signe de l'écart
filtered_comparison["COLOR"] = np.where(
    filtered_comparison["ECART_TEMPERATURE"] > 0, " " + ville1, " " + ville2
)

fig = px.scatter(
    filtered_comparison,
    x="DATE_OBS",
    y="ECART_TEMPERATURE",
    color="COLOR",
    title=f"📈 Écart de température : {ville1} vs {ville2}",
    color_discrete_map={f" {ville1}": "blue", f" {ville2}": "red"},
)
fig.update_traces(mode="lines+markers")
fig.update_layout(xaxis_title="Date", yaxis_title="Écart (°C)", legend_title="Ville la + chaude")

st.plotly_chart(fig)

st.title("📅 Évolution annuelle par ville")

selected_metric = st.radio("Choisissez la métrique :", ["TEMPERATURE_MOYENNE_ANNUELLE", "HUMIDITE_MOYENNE_ANNUELLE"])
selected_cities = st.multiselect("Sélectionnez les villes :", df_yearly["CITY"].unique(), default=df_yearly["CITY"].unique())

filtered_yearly = df_yearly[df_yearly["CITY"].isin(selected_cities)]

fig2 = px.line(
    filtered_yearly,
    x="ANNEE",
    y=selected_metric,
    color="CITY",
    markers=True,
    title=f"📊 {selected_metric.replace('_', ' ').capitalize()} par an"
)
fig2.update_layout(xaxis_title="Année", yaxis_title="Valeur")
st.plotly_chart(fig2)

# --- Fermeture de la connexion ---
conn.close()
