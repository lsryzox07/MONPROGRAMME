
import streamlit as st
import pandas as pd

# Liste d'exercices par groupe musculaire
exercises = {
    "Pectoraux": ["Développé couché", "Développé incliné", "Ecarté poulie", "Pompes"],
    "Dos": ["Tractions", "Tirage horizontal", "Tirage vertical", "Rowing barre"],
    "Jambes": ["Presse 45°", "Squat", "Fentes", "Leg curl", "Leg extension"],
    "Épaules": ["Développé militaire", "Élévations latérales", "Oiseau", "Développé haltères"],
    "Biceps": ["Curl barre", "Curl haltères", "Curl pupitre"],
    "Triceps": ["Extension poulie", "Dips", "Barre front"],
    "Abdos": ["Crunch", "Relevé de jambes", "Gainage", "Crunch à la poulie"],
    "Mollets": ["Mollets debout", "Mollets assis"]
}

# Initialiser la session
if "seances" not in st.session_state:
    st.session_state["seances"] = {jour: [] for jour in ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]}

st.title("🏋️‍♀️ Générateur de Séances de Musculation Personnalisées")

# Choix du jour
jour = st.selectbox("📅 Choisis un jour :", list(st.session_state["seances"].keys()))

# Choix du groupe musculaire
groupe = st.selectbox("💪 Groupe musculaire :", list(exercises.keys()))

# Choix de l'exercice
exercice = st.selectbox("🏋️ Exercice :", exercises[groupe])

# Paramètres
series = st.number_input("Nombre de séries :", min_value=1, max_value=10, value=3)
reps = st.number_input("Nombre de répétitions :", min_value=1, max_value=30, value=12)
charge = st.text_input("Charge (kg ou Poids du corps) :", value="Poids du corps")

# Bouton pour ajouter à la séance
if st.button("➕ Ajouter à la séance"):
    st.session_state["seances"][jour].append({
        "Groupe": groupe,
        "Exercice": exercice,
        "Séries": series,
        "Répétitions": reps,
        "Charge": charge
    })
    st.success(f"{exercice} ajouté à la séance du {jour} !")

# Affichage de la séance
st.subheader(f"📋 Séance du {jour}")
df = pd.DataFrame(st.session_state["seances"][jour])
if not df.empty:
    st.dataframe(df)
else:
    st.info("Aucun exercice ajouté pour ce jour.")

# Sauvegarde
if st.button("💾 Exporter toutes les séances (Excel)"):
    all_days = []
    for jour, exos in st.session_state["seances"].items():
        for exo in exos:
            all_days.append({"Jour": jour, **exo})
    df_export = pd.DataFrame(all_days)
    df_export.to_excel("programme_complet.xlsx", index=False)
    st.success("Fichier Excel exporté : programme_complet.xlsx")

# Footer
st.markdown("---")
st.markdown("Créez vos séances jour par jour avec des exercices ciblés et exportez le tout pour votre suivi.")
