# 📊 Exploration et contrôle de qualité — Enquête Emploi (INSEE, 2024)

Ce projet propose une **analyse exploratoire des micro-données de l’Enquête Emploi 2024 (INSEE)**,
avec un focus sur la **cohérence du jeu de données**, sa **structure temporelle (trimestres)**
et un **diagnostic de qualité des données**.

L’objectif est de réaliser une **étape préalable indispensable** avant toute analyse
économétrique ou de data science appliquée au marché du travail.

---

## 🎯 Objectifs du projet

- Vérifier la **volumétrie** et la répartition des observations sur l’année 2024  
- Analyser la **structure temporelle** (répartition par trimestre)  
- Identifier les **variables les plus affectées par des valeurs manquantes**  
- Fournir une base méthodologique solide pour des analyses ultérieures  
  (économétrie, data science, machine learning)

---

## 🧩 Données utilisées

- **Source** : Enquête Emploi (INSEE), micro-données 2024  
- **Format** : fichier Parquet  
- **Taille** : ~350 000 observations, 80+ variables  

⚠️ **Les données ne sont pas incluses dans ce dépôt**  
Les micro-données de l’Enquête Emploi ne sont pas distribuées ici pour des raisons de
**volume** et de **conditions de diffusion**.

Pour exécuter l’application localement, le fichier suivant doit être placé dans un dossier `data/` :
```
data/FD_EEC_2024.parquet
```

---

## 🛠️ Technologies utilisées

- **Python**
- **Pandas**
- **Streamlit**
- **PyArrow**

---

## 🚀 Lancer l’application en local

1. Installer les dépendances :
```bash
pip install -r requirements.txt
```
2. Lancer l’application Streamlit :
```bash
streamlit run app.py
```
3.Ouvrir le navigateur à l’adresse : 
```
http://localhost:8501
```

