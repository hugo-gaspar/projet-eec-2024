import streamlit as st
import pandas as pd
from collections import Counter

# ============================
# Page
# ============================
st.set_page_config(
    page_title="Exploration et contrôle de qualité — Enquête Emploi 2024",
    layout="wide"
)

st.title("📊 Exploration et contrôle de qualité des micro-données de l’Enquête Emploi (INSEE, 2024)")
st.caption(
    "Analyse exploratoire : volumétrie, structure temporelle (trimestres) et qualité des données "
    "en amont d’analyses économétriques et de data science."
)

@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_parquet("data/FD_EEC_2024.parquet")


df = load_data()

# ============================
# Préparation TRIM + effectifs
# ============================
trim = df["TRIM"].astype(str).str.strip()
vals = trim[trim != ""].tolist()
c = Counter(vals)

t1 = c.get("1", 0)
t2 = c.get("2", 0)
t3 = c.get("3", 0)
t4 = c.get("4", 0)
total = len(vals)

counts_df = pd.DataFrame(
    [("1", t1), ("2", t2), ("3", t3), ("4", t4)],
    columns=["TRIM", "effectifs"]
)
counts_df["TRIM"] = counts_df["TRIM"].astype(str)

# Pour le chart Streamlit: index = TRIM (trié), colonne = effectifs
chart_df = counts_df.copy().sort_values("TRIM").set_index("TRIM")

# ============================
# KPI
# ============================
k1, k2, k3, k4, k5 = st.columns([1.4, 1, 1, 1, 1])
k1.metric("Observations (2024)", f"{total:,}".replace(",", " "))
k2.metric("T1", f"{t1:,}".replace(",", " "))
k3.metric("T2", f"{t2:,}".replace(",", " "))
k4.metric("T3", f"{t3:,}".replace(",", " "))
k5.metric("T4", f"{t4:,}".replace(",", " "))

st.divider()

# ============================
# Layout principal
# ============================
left, right = st.columns([1.05, 1.7])

with left:
    st.subheader("1️⃣ Présentation générale du jeu de données")
    st.write("**Dimensions :**", df.shape)

    with st.expander("Voir les 20 premières variables"):
        st.write(list(df.columns[:20]))

    st.subheader("2️⃣ Effectifs par trimestre")
    st.dataframe(counts_df, use_container_width=True, hide_index=True)

    csv_bytes = counts_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Télécharger le tableau (CSV)",
        data=csv_bytes,
        file_name="effectifs_par_trimestre_EEC_2024.csv",
        mime="text/csv",
    )

with right:
    st.subheader("📈 Répartition des observations par trimestre")

    st.bar_chart(
        chart_df["effectifs"],
        use_container_width=True
    )

    st.caption("Graphique en barres pour une lecture rapide des effectifs par trimestre.")

st.divider()

# ============================
# Interprétation
# ============================
st.subheader("3️⃣ Interprétation")

st.write(
    f"""
Sur l’année 2024, l’échantillon contient **{str(total).replace(",", " ")}** observations,
réparties de manière relativement homogène entre les quatre trimestres :

- **T1 : {str(t1).replace(",", " ")}**
- **T2 : {str(t2).replace(",", " ")}**
- **T3 : {str(t3).replace(",", " ")}**
- **T4 : {str(t4).replace(",", " ")}**

Ce contrôle de volumétrie et de structure temporelle constitue une étape préalable avant toute analyse
économétrique ou de data science, afin de vérifier la cohérence du jeu de données et d’anticiper les
traitements nécessaires (pondérations, gestion des valeurs manquantes, dictionnaires de variables).
"""
)

st.divider()

# ============================
# Qualité des données — Top 10 manquants
# ============================
st.subheader("4️⃣ Qualité des données — Top 10 variables les plus manquantes")

missing_rate = df.isna().mean().sort_values(ascending=False)
missing_df = missing_rate.reset_index()
missing_df.columns = ["variable", "taux_manquant"]
missing_df["taux_manquant_%"] = (missing_df["taux_manquant"] * 100).round(2)

st.dataframe(
    missing_df[["variable", "taux_manquant_%"]].head(10),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Un taux de valeurs manquantes élevé n’implique pas nécessairement une erreur : "
    "il doit être interprété à la lumière du questionnaire et du champ de l’enquête."
)

st.divider()

# ============================
# Exploration par trimestre
# ============================
st.subheader("5️⃣ Exploration par trimestre")

selected_trim = st.selectbox("Sélectionner un trimestre", ["1", "2", "3", "4"], index=0)
df_t = df[trim == selected_trim].copy()

st.write("**Dimensions du sous-échantillon :**", df_t.shape)

with st.expander("Afficher un aperçu (20 premières lignes)"):
    st.dataframe(df_t.head(20), use_container_width=True)

with st.expander("Top 10 des variables les plus manquantes (trimestre sélectionné)"):
    miss_t = df_t.isna().mean().sort_values(ascending=False).reset_index()
    miss_t.columns = ["variable", "taux_manquant"]
    miss_t["taux_manquant_%"] = (miss_t["taux_manquant"] * 100).round(2)
    st.dataframe(
        miss_t[["variable", "taux_manquant_%"]].head(10),
        use_container_width=True,
        hide_index=True
    )

st.divider()

# ============================
# Méthodologie & limites
# ============================
st.subheader("6️⃣ Méthodologie, limites et prolongements")

with st.expander("Méthodologie"):
    st.write(
        """
- **Source** : micro-données de l’Enquête Emploi (INSEE, 2024).
- **Objectif** : contrôle de cohérence, structure temporelle et diagnostic de qualité.
- **Traitements** : chargement des données, nettoyage léger des variables temporelles, agrégation par trimestre, visualisation.
- **Approche** : analyse exploratoire préalable à toute modélisation.
"""
    )

with st.expander("Limites et pistes d’amélioration"):
    st.write(
        """
- Les variables catégorielles sont codées et nécessitent l’utilisation du dictionnaire des modalités pour une interprétation complète.
- Une analyse du chômage ou de l’emploi requiert l’identification d’une variable cible exploitable et la prise en compte d’éventuelles pondérations.
- Prolongements possibles :
  - jointure avec le fichier `Varmod_EEC_2024.csv`,
  - indicateurs trimestriels par sexe, âge ou région,
  - analyses économétriques ou modèles prédictifs.
"""
    )
