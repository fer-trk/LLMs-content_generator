from pathlib import Path

import streamlit as st


_STYLESHEET = Path(__file__).parent / "assets" / "interface.css"


def load_styles():
    st.html(_STYLESHEET)


def show_intro(message, submission_number):
    intro = st.components.v2.component(
        "kandinsky_intro",
        isolate_styles=False,
        html="""
            <div class="kandinsky-hero">
                <div class="kandinsky-intro">
                    <h1>Generador de contenido con IA</h1>
                    <p>Crea un borrador en español para tu plataforma, audiencia y tono.</p>
                </div>
                <div class="kandinsky-art" aria-hidden="true">
                    <span class="arc"></span>
                    <span class="disc"></span>
                    <span class="wedge"></span>
                    <span class="square"></span>
                    <span class="line"></span>
                </div>
            </div>
            <div class="generation-message" role="status"></div>
        """,
        css="""
            .generation-message {
                position: absolute;
                width: 1px;
                height: 1px;
                overflow: hidden;
                clip-path: inset(50%);
                white-space: nowrap;
            }
        """,
        js="""
            export default function ({ parentElement, data }) {
                document.documentElement.lang = "es";
                const status = parentElement.querySelector(".generation-message");
                status.textContent = "";
                let frame = requestAnimationFrame(() => {
                    frame = requestAnimationFrame(() => {
                        status.textContent = data?.message ?? "";
                    });
                });
                return () => cancelAnimationFrame(frame);
            }
        """,
    )
    intro(key="intro", data={"message": message, "submission": submission_number})


def copy_content(content):
    copy_button = st.components.v2.component(
        "copy_generated_content",
        html="""
            <button type="button">Copiar contenido</button>
            <p role="status"></p>
            <label hidden>
                Texto generado para copiar manualmente
                <textarea rows="4" readonly></textarea>
            </label>
        """,
        css="""
            :host {
                color: var(--st-text-color);
                font-family: var(--st-font);
            }
            button, textarea {
                box-sizing: border-box;
                width: 100%;
                font: inherit;
                font-size: 1rem;
                color: inherit;
                border: 1px solid var(--st-border-color);
                border-radius: 0.5rem;
                background: var(--st-background-color);
                scroll-margin-top: 4.5rem;
            }
            button {
                min-height: 2.75rem;
                padding: 0.375rem 0.75rem;
                cursor: pointer;
            }
            button:hover {
                background: var(--st-secondary-background-color);
            }
            :is(button, textarea):focus-visible {
                outline: 3px solid currentColor;
                outline-offset: 3px;
            }
            p {
                margin: 0;
            }
            p:not(:empty) {
                margin-top: 0.5rem;
            }
            label {
                display: block;
                margin-top: 0.5rem;
            }
            label[hidden] {
                display: none;
            }
            textarea {
                display: block;
                padding: 0.5rem;
                margin-top: 0.25rem;
                resize: vertical;
            }
        """,
        js="""
            export default function ({ parentElement, data }) {
                const button = parentElement.querySelector("button");
                const status = parentElement.querySelector("[role='status']");
                const manualCopy = parentElement.querySelector("label");
                const text = parentElement.querySelector("textarea");
                const controller = new AbortController();
                const { signal } = controller;
                status.textContent = "";
                manualCopy.hidden = true;
                text.value = data;

                button.addEventListener("click", async () => {
                    try {
                        await navigator.clipboard.writeText(data);
                    } catch {
                        if (signal.aborted) return;
                        status.textContent = "Copia manualmente el texto seleccionado.";
                        manualCopy.hidden = false;
                        text.focus();
                        text.select();
                        return;
                    }
                    if (signal.aborted) return;
                    manualCopy.hidden = true;
                    status.textContent = "Contenido copiado al portapapeles.";
                }, { signal });

                return () => controller.abort();
            }
        """,
    )
    copy_button(key="copy_result", data=content)
