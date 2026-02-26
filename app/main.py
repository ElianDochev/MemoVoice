import streamlit as st
from prompts import PRIMARY_SYSTEM_PROMPT
from ollama_client import OllamaClient

st.set_page_config(page_title="LLM Script → D‑ID Video", layout="centered")
st.title("LLM Script → D‑ID Video")

if "script" not in st.session_state:
    st.session_state["script"] = ""

ollama = OllamaClient()

with st.form("script_form"):
    subject = st.text_input("Sujet (Subject)")
    context = st.text_area("Contexte (Context)")
    submitted = st.form_submit_button("Générer le script (Generate Script)")

if submitted and subject.strip() and context.strip():
    user_prompt = f"""Subject: {subject}\nContext: {context}\nConstraints: \n- Durée: maximum ~30 secondes\n- Ton: clair, dynamique, accessible\n- Public: grand public"""
    with st.spinner("Génération du script en cours..."):
        try:
            script = ollama.generate_script(PRIMARY_SYSTEM_PROMPT, user_prompt)
            st.session_state["script"] = script
        except Exception as e:
            st.error(f"Erreur lors de la génération du script: {e}")

if st.session_state["script"]:
    st.subheader("Script généré (Generated Script)")
    st.text_area("Script", st.session_state["script"], height=200, key="script_display")
