<p align="center">
  <img src="./Generador LLM en acuarela abstracta.png" alt="LLM Content Generator — composición abstracta inspirada en Kandinsky, con pluma, escritura y geometrías en azul petróleo y magenta. Prompt engineering, Generative AI y Groq. FER-TRK." width="75%">
</p>

# LLM Content Generator

**Generación de contenido adaptado a plataformas digitales mediante modelos de lenguaje y prompt engineering.**

![Python](https://img.shields.io/badge/Python-005B73?style=for-the-badge&logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-005B73?style=for-the-badge&logo=streamlit&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-BA0065?style=for-the-badge&logo=langchain&logoColor=white) ![Groq](https://img.shields.io/badge/Groq-BA0065?style=for-the-badge) ![GPT-OSS 20B](https://img.shields.io/badge/GPT--OSS%2020B-BA0065?style=for-the-badge) ![unittest](https://img.shields.io/badge/unittest-005B73?style=for-the-badge)

> Prueba de concepto educativa (POC). Nivel Esencial implementado y comprobado con respuestas reales durante el desarrollo. Las ampliaciones de la hoja de ruta aún no están implementadas.

## Sobre el proyecto

Aplicación web que genera borradores en español para Blog, LinkedIn, Instagram y Twitter/X. A partir del tema, la audiencia, la plataforma y el tono, construye instrucciones específicas y obtiene una respuesta del modelo `openai/gpt-oss-20b` mediante Groq.

- Adaptación del formato y extensión mediante prompts específicos por plataforma.
- Vista previa del contenido y del prompt utilizado.
- Copia al portapapeles y descarga del resultado como archivo de texto.
- Validación de entradas y manejo básico de errores.
- Conservación del último resultado en la sesión y aviso de longitud para X.

[Arquitectura](#arquitectura) · [Resultados](#resultados-y-validación) · [Instalación](#instalación-y-ejecución) · [Documentación](#documentación-y-divulgación)

## Arquitectura

<img src="./assets/architecture.svg" alt="Streamlit recoge los datos del formulario; Prompt builder genera instrucciones; LangChain y ChatGroq invocan GPT-OSS 20B en Groq; la respuesta se presenta en Streamlit para revisión humana y descarga TXT." width="100%">

| Archivo | Responsabilidad |
| --- | --- |
| `app.py` | Formulario, validación, sesión y presentación del resultado |
| `prompt_builder.py` | Construcción dinámica de instrucciones |
| `llm_service.py` | Integración con el proveedor y gestión de respuestas |
| `tests/` | Pruebas automatizadas y comprobación con el modelo real |

## Prompt engineering

Cada plataforma tiene reglas propias de estructura, longitud y estilo. El modelo recibe esas reglas junto con los datos del formulario.

| Plataforma | Formato solicitado | Extensión objetivo |
| --- | --- | --- |
| Blog | Artículo con título y secciones | 500–700 palabras |
| LinkedIn | Publicación profesional | 120–220 palabras |
| Instagram | Copy, llamada a la acción y hashtags | 80–150 palabras |
| Twitter/X | Publicación única | Hasta 280 caracteres |

Los rangos son criterios de diseño del proyecto. No se garantiza su cumplimiento ni la exactitud factual mediante el prompt.

## Resultados y validación

La documentación original registra siete pruebas automatizadas con respuestas simuladas y cuatro generaciones reales para un mismo tema, audiencia y tono.

| Plataforma | Resultado observado |
| --- | --- |
| Blog | 674 palabras |
| LinkedIn | 157 palabras |
| Instagram | 96 palabras |
| Twitter/X | 237 caracteres |

Estas muestras cumplieron las extensiones solicitadas. No constituyen un benchmark ni una evaluación general de la calidad del modelo. La persona usuaria debe revisar el contenido antes de publicarlo.

## Instalación y ejecución

Requisitos: Python 3.12 recomendado, Git, conexión a Internet y una [API key de Groq](https://console.groq.com/keys).

**Windows (PowerShell)**

```powershell
git clone https://github.com/fer-trk/LLMs-content_generator.git
cd LLMs-content_generator
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Editar `.env` localmente:

```dotenv
GROQ_API_KEY=tu_clave_real
GROQ_MODEL=openai/gpt-oss-20b
```

No publicar la clave. Comprobar que Git ignora `.env`.

```powershell
git check-ignore .env
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Abrir http://localhost:8501. En macOS/Linux, utilizar `.venv/bin/python`; las instrucciones completas están en la [guía del proyecto](PROJECT_GUIDE.md#instalación).

### Pruebas

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Para realizar peticiones reales (consume cuota del proveedor):

```powershell
.\.venv\Scripts\python.exe tests/check_live_generation.py
```

## Limitaciones y evolución

La versión actual utiliza un único LLM remoto, requiere una clave de Groq y no guarda un historial permanente. No publica automáticamente en redes sociales ni genera imágenes. El aviso de longitud para X es un conteo básico, no una validación completa de esa plataforma.

La selección de modelos, Docker, trazabilidad, generación multilingüe, RAG, agentes y evaluación ampliada son propuestas futuras, no funcionalidades disponibles.

## Documentación y divulgación

- [Guía técnica y educativa completa](PROJECT_GUIDE.md): instalación, explicación del código, pruebas, resolución de problemas y hoja de ruta por niveles.
- [Manual de construcción del proyecto](docs/manual-del-proyecto.md): código, glosario y catálogo de prompts.
- [Artículo publicado en Medium](https://medium.com/@fernandatorokpolito/de-un-formulario-a-un-texto-publicable-una-poc-de-generaci%C3%B3n-de-contenido-con-python-y-un-llm-bfc714f81044): de un formulario a un texto publicable.
- [Copia del artículo](docs/articulo-medium.md).

---

[FER-TRK · Portfolio](https://github.com/fer-trk)
