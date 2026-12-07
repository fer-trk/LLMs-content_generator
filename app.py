import streamlit as st
from dotenv import load_dotenv

from interface import copy_content, load_styles, show_intro
from llm_service import LLMConfigurationError, generate_content
from prompt_builder import build_prompt


load_dotenv()

st.set_page_config(
    page_title="Generador de contenido",
    page_icon="✍️",
    layout="wide",
)

load_styles()
intro = st.container()

with st.container(key="editor"):
    st.header("Configura el contenido", anchor=False)
    with st.form("content_form"):
        topic = st.text_area(
            "Tema (obligatorio)",
            key="topic",
            placeholder="Ejemplo: beneficios de aprender inteligencia artificial",
        )
        audience = st.text_input(
            "Audiencia (obligatoria)",
            key="audience",
            placeholder="Ejemplo: personas que están empezando a programar",
        )
        platform_column, tone_column = st.columns(2)
        with platform_column:
            platform = st.selectbox(
                "Plataforma",
                options=["Blog", "LinkedIn", "Instagram", "Twitter/X"],
            )
        with tone_column:
            tone = st.selectbox(
                "Tono",
                options=["Profesional", "Cercano", "Divulgativo", "Inspirador"],
            )
        submitted = st.form_submit_button("Generar contenido", type="primary")

announcement = ""
missing_fields = []
if submitted:
    st.session_state.submission_number = st.session_state.get("submission_number", 0) + 1
    if not topic.strip():
        missing_fields.append("topic")
    if not audience.strip():
        missing_fields.append("audience")

    if missing_fields:
        validation_message = {
            ("topic", "audience"): "Completa el tema y la audiencia antes de continuar.",
            ("topic",): "Completa el campo Tema antes de continuar.",
            ("audience",): "Completa el campo Audiencia antes de continuar.",
        }[tuple(missing_fields)]
        with st.container(key="validation"):
            st.warning(validation_message)
    else:
        prompt = build_prompt(
            topic=topic,
            platform=platform,
            audience=audience,
            tone=tone,
        )

        try:
            with st.spinner("Generando contenido..."):
                generated_content = generate_content(prompt)
        except LLMConfigurationError as error:
            st.error(str(error))
        except Exception:
            st.error(
                "No se pudo generar el contenido. Comprueba tu conexión, "
                "la clave de Groq y vuelve a intentarlo."
            )
        else:
            # Conserva el resultado cuando Streamlit vuelve a ejecutar la interfaz.
            st.session_state["result"] = {
                "content": generated_content,
                "prompt": prompt,
                "platform": platform,
            }
            announcement = (
                f"Contenido generado para {platform}. Ya puedes copiarlo o descargarlo."
            )

if "result" in st.session_state:
    result = st.session_state["result"]
    content = result["content"]
    with st.container(key="generated"):
        st.header(f"Contenido generado para {result['platform']}", anchor=False)
        if result["platform"] == "Twitter/X" and len(content) > 280:
            st.warning(
                f"El texto tiene {len(content)} caracteres y supera el límite "
                "de 280. Acórtalo antes de publicar o vuelve a generar."
            )
        copy_column, download_column = st.columns(2)
        with copy_column:
            copy_content(content)
        with download_column:
            st.download_button(
                "Descargar como texto (.txt)",
                data=content,
                file_name="contenido_generado.txt",
                mime="text/plain",
                on_click="ignore",
                width="stretch",
            )
        st.markdown(content)
        with st.expander("Ver el prompt utilizado"):
            st.code(result["prompt"], language="text")

with intro:
    show_intro(announcement, st.session_state.get("submission_number", 0), missing_fields)
