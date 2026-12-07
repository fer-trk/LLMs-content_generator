from pathlib import Path

import streamlit as st


_STYLESHEET = Path(__file__).parent / "assets" / "interface.css"


def load_styles():
    st.html(_STYLESHEET)


def show_intro(message, submission_number, missing_fields):
    intro = st.components.v2.component(
        "kandinsky_intro",
        isolate_styles=False,
        html="""
            <div class="kandinsky-hero">
                <div class="kandinsky-intro">
                    <h1>Generador de contenido con IA</h1>
                    <p>Crea un borrador en español para tu plataforma, audiencia y tono.</p>
                </div>
                <img class="kandinsky-art" src="./app/static/kandinsky-chalk.webp"
                    alt="" width="1200" height="800" decoding="async">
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
        js=r"""
            const fields = {
                topic: ".st-key-topic textarea",
                audience: ".st-key-audience input",
            };
            const errorId = "content-form-validation";
            let focusedSubmission;

            function labelCloudToolbar() {
                const actions = Array.from(document.querySelectorAll(
                    '[data-testid="stToolbarActionButton"] button'
                ));
                const iconActions = actions.filter(button =>
                    !button.textContent.trim() &&
                    button.querySelector('[data-testid="stToolbarActionButtonIcon"]')
                );
                const primaryAction = actions.find(button => button.textContent.trim());
                const labels = {
                    Fork: ["Ver el código en GitHub (abre otra pestaña)"],
                    Share: ["Añadir o quitar de favoritos", "Editar la aplicación"],
                }[primaryAction?.textContent.trim()];

                // Cloud has different toolbar layouts for visitors and signed-in owners.
                // Leave future layouts and labels provided by Streamlit alone.
                if (!labels || iconActions.length !== labels.length) return;
                iconActions.forEach((button, index) => {
                    if (!button.getAttribute("aria-label")?.trim()) {
                        button.setAttribute("aria-label", labels[index]);
                    }
                });
            }

            export default function ({ parentElement, data }) {
                document.documentElement.lang = "es";
                const status = parentElement.querySelector(".generation-message");
                const missing = new Set(data?.missingFields);

                function updateAccessibility() {
                    labelCloudToolbar();

                    const error = document.querySelector('.st-key-validation [role="alert"]');
                    if (error) error.id = errorId;
                    for (const [name, selector] of Object.entries(fields)) {
                        const field = document.querySelector(selector);
                        if (!field) continue;
                        field.setAttribute("aria-required", "true");
                        const descriptions = (field.getAttribute("aria-describedby") ?? "")
                            .split(/\\s+/).filter(id => id && id !== errorId);
                        if (missing.has(name) && error) {
                            field.setAttribute("aria-invalid", "true");
                            descriptions.push(errorId);
                        } else {
                            field.removeAttribute("aria-invalid");
                        }
                        if (descriptions.length) {
                            field.setAttribute("aria-describedby", descriptions.join(" "));
                        } else {
                            field.removeAttribute("aria-describedby");
                        }
                    }
                    const firstInvalid = missing.values().next().value;
                    if (error && firstInvalid && focusedSubmission !== data.submission) {
                        const field = document.querySelector(fields[firstInvalid]);
                        if (field) {
                            focusedSubmission = data.submission;
                            field.focus({ preventScroll: true });
                            field.scrollIntoView({ block: "nearest" });
                        }
                    }
                }

                // Streamlit can mount the form and the cloud toolbar after the component.
                const observer = new MutationObserver(updateAccessibility);
                observer.observe(document.body, { childList: true, subtree: true });
                updateAccessibility();

                status.textContent = "";
                let frame = requestAnimationFrame(() => {
                    frame = requestAnimationFrame(() => {
                        status.textContent = data?.message ?? "";
                    });
                });
                return () => {
                    observer.disconnect();
                    cancelAnimationFrame(frame);
                };
            }
        """,
    )
    intro(
        key="intro",
        data={
            "message": message,
            "submission": submission_number,
            "missingFields": missing_fields,
        },
    )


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
