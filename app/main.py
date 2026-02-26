import streamlit as st
from prompts import PRIMARY_SYSTEM_PROMPT, REVISION_SYSTEM_PROMPT
from ollama_client import OllamaClient
from did_client import DIDClient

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
if "video_id" not in st.session_state:
    st.session_state["video_id"] = ""
if "video_url" not in st.session_state:
    st.session_state["video_url"] = ""
if "video_status" not in st.session_state:
    st.session_state["video_status"] = ""
if "show_feedback" not in st.session_state:
    st.session_state["show_feedback"] = False
if "subject" not in st.session_state:
    st.session_state["subject"] = ""
if "context" not in st.session_state:
    st.session_state["context"] = ""

ollama = OllamaClient()
did = DIDClient()

with st.form("script_form"):
    subject = st.text_input("Sujet (Subject)", value=st.session_state["subject"])
    context = st.text_area("Contexte (Context)", value=st.session_state["context"])
    submitted = st.form_submit_button("Générer le script (Generate Script)")

if submitted and subject.strip() and context.strip():
    st.session_state["subject"] = subject.strip()
    st.session_state["context"] = context.strip()
    user_prompt = f"""Subject: {subject}\nContext: {context}\nConstraints: \n- Durée: maximum ~30 secondes\n- Ton: clair, dynamique, accessible\n- Public: grand public"""
    with st.spinner("Génération du script en cours..."):
        try:
            script = ollama.generate_script(PRIMARY_SYSTEM_PROMPT, user_prompt)
            st.session_state["script"] = script
            st.session_state["script_approved"] = False
            st.session_state["previous_script"] = script
            st.session_state["video_id"] = ""
            st.session_state["video_url"] = ""
            st.session_state["video_status"] = ""
        except Exception as e:
            st.error(f"Erreur lors de la génération du script: {e}")

if st.session_state["script"]:
    st.subheader("Script généré (Generated Script)")
    st.text_area("Script", st.session_state["script"], height=200, key="script_display")

    if not st.session_state["script_approved"]:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Approuver et générer la vidéo (Approve & Generate Video)"):
                st.session_state["script_approved"] = True
        with col2:
            if st.button("🔁 Réviser le script (Revise Script)"):
                st.session_state["feedback"] = ""
                st.session_state["show_feedback"] = True
                st.rerun()

    if st.session_state.get("show_feedback", False) and not st.session_state["script_approved"]:
        st.info("Veuillez indiquer pourquoi vous souhaitez réviser le script.")
        with st.form("revision_form"):
            feedback = st.text_area(
                "Votre retour (Your feedback)",
                key="feedback_box",
                value=st.session_state.get("feedback", ""),
            )
            regenerate = st.form_submit_button("Regénérer (Regenerate)")
        if regenerate and feedback.strip():
            st.session_state["feedback"] = feedback.strip()
            revision_prompt = (
                f"Subject: {st.session_state['subject']}\nContext: {st.session_state['context']}\n\nPrevious script:\n"
                f"""{st.session_state['script']}"""
                f"\n\nUser feedback (why refused):\n"
                f"""{st.session_state['feedback']}"""
            )
            with st.spinner("Révision du script en cours..."):
                try:
                    revised_script = ollama.generate_script(REVISION_SYSTEM_PROMPT, revision_prompt)
                    st.session_state["script"] = revised_script
                    st.session_state["previous_script"] = revised_script
                    st.session_state["show_feedback"] = False
                    st.rerun()
                except Exception as e:
                    st.error(f"Erreur lors de la révision du script: {e}")
        elif regenerate:
            st.warning("Merci de renseigner un retour avant de régénérer.")

if st.session_state["script_approved"] and st.session_state["script"] and not st.session_state["video_url"]:
    st.subheader("Génération de la vidéo D-ID en cours...")
    try:
        with st.spinner("Création de la vidéo via D-ID, cela peut prendre jusqu'à 2-3 minutes..."):
            video_id = did.create_video(st.session_state["script"])
            st.session_state["video_id"] = video_id
            video_url = did.poll_video(video_id)
            st.session_state["video_url"] = video_url
            st.session_state["video_status"] = "done"
    except Exception as e:
        st.error(f"Erreur lors de la génération de la vidéo: {e}")
        st.session_state["video_status"] = "error"


import requests

if st.session_state.get("video_url"):
    st.subheader("Vidéo générée (Generated Video)")
    st.video(st.session_state["video_url"])
    try:
        video_bytes = None
        if st.session_state.get("video_url"):
            resp = requests.get(st.session_state["video_url"], timeout=60)
            resp.raise_for_status()
            video_bytes = resp.content
        if video_bytes:
            st.download_button(
                label="Télécharger la vidéo MP4 (Download MP4)",
                data=video_bytes,
                file_name="video.mp4",
                mime="video/mp4"
            )
    except Exception as e:
        st.warning(f"Impossible de télécharger la vidéo: {e}")
