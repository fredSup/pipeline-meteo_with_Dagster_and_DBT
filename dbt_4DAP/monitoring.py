import streamlit as st
import json
import os
import pandas as pd

st.title("🧭 Monitoring DBT")

# === 1. Vérifier l'existence des fichiers compilés ===
compiled_path = "target/run"
compiled = os.path.exists(compiled_path) and len(os.listdir(compiled_path)) > 0
st.subheader("📦 Modèles DBT")
st.markdown(f"**Compilation :** {'✅ OK' if compiled else '❌ Pas compilé'}")

# === 2. Charger les résultats de test ===
st.subheader("🧪 Résultats des tests DBT")

run_results_path = "target/run_results.json"
if os.path.exists(run_results_path):
    with open(run_results_path, "r") as f:
        run_results = json.load(f)

    # Date de la dernière exécution
    generated_at = run_results.get("metadata", {}).get("generated_at")
    if generated_at:
        st.markdown(f"🕒 **Dernière exécution :** `{generated_at}`")

    test_results = run_results.get("results", [])
    tests_data = []

    for res in test_results:
        if res.get("unique_id", "").startswith("test."):
            name = res.get("unique_id", "unknown").split('.')[-1]
            status = res.get("status", "unknown")
            result_label = "✅ Passé" if status == "pass" else "❌ Échoué"
            tests_data.append({
                "Test": name,
                "Resultat": result_label,
                "Status brut": status,
                "SQL compilé": res.get("compiled_code", "")
            })

    if tests_data:
        df_tests = pd.DataFrame(tests_data)
        nb_failures = df_tests["Resultat"].str.contains("Échoué").sum()

        # 🚨 Alerte si des tests ont échoué
        if nb_failures > 0:
            st.error(f"🚨 Attention : {nb_failures} test(s) ont échoué !")
        else:
            st.success("✅ Tous les tests sont passés. Rien à signaler.")

        # Affichage tableau
        st.markdown(f"**Tests échoués :** `{nb_failures}`")
        st.dataframe(df_tests[["Test", "Resultat"]], use_container_width=True)

        # 📊 Synthèse graphique
        st.subheader("📊 Synthèse par statut")
        st.bar_chart(df_tests["Resultat"].value_counts())

        # 🛠️ Détails des erreurs (SQL compilé)
        if nb_failures > 0:
            st.subheader("🛠️ Détails des tests échoués")
            for index, row in df_tests[df_tests["Resultat"] == "❌ Échoué"].iterrows():
                st.markdown(f"**Test :** `{row['Test']}`")
                with st.expander("Voir le SQL compilé"):
                    st.code(row["SQL compilé"], language="sql")

    else:
        st.warning("Aucun test trouvé dans run_results.json.")
else:
    st.error("Fichier `run_results.json` non trouvé. As-tu bien lancé `dbt test` ?")
