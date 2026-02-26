import streamlit as st
from prompts import PRIMARY_SYSTEM_PROMPT, REVISION_SYSTEM_PROMPT
from ollama_client import OllamaClient

st.set_page_config(page_title="LLM Script → D‑ID Video", layout="centered")
st.title("LLM Script → D‑ID Video")

if "script" not in st.session_state:
    st.session_state["script"] = ""
if "script_approved" not in st.session_state:
    st.session_state["script_approved"] = False
if "feedback" not in st.session_state:
    st.session_state["feedback"] = ""
if "previous_script" not in st.session_state:
    st.session_state["previous_script"] = ""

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
            st.session_state["script_approved"] = False
            st.session_state["previous_script"] = script
        except Exception as e:
            st.error(f"Erreur lors de la génération du script: {e}")

if st.session_state["script"]:
    st.subheader("Script généré (Generated Script)")
    st.text_area("Script", st.session_state["script"], height=200, key="script_display")

    if not st.session_state["script_approved"]:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Approuver et continuer (Approve & Continue)"):
                st.session_state["script_approved"] = True
        with col2:
            if st.button("🔁 Réviser le script (Revise Script)"):
                st.session_state["feedback"] = ""
                st.session_state["show_feedback"] = True

    if st.session_state.get("show_feedback", False) and not st.session_state["script_approved"]:
        st.info("Veuillez indiquer pourquoi vous souhaitez réviser le script.")
        feedback = st.text_area("Votre retour (Your feedback)", key="feedback_box")
        if st.button("Regénérer (Regenerate)") and feedback.strip():
            revision_prompt = f"Subject: {subject}\nContext: {context}\n\nPrevious script:\n"""{st.session_state['script']}"""\n\nUser feedback (why refused):\n"""{feedback}"""
            with st.spinner("Révision du script en cours..."):
                try:
                    revised_script = ollama.generate_script(REVISION_SYSTEM_PROMPT, revision_prompt)
                    st.session_state["script"] = revised_script
                    st.session_state["previous_script"] = revised_script
                    st.session_state["show_feedback"] = False
                except Exception as e:
                    st.error(f"Erreur lors de la révision du script: {e}")
