# YouTube Assistant 🎥

A Streamlit app that answers questions about YouTube videos using AI.

## Setup

1. Clone the repository
```bash
git clone https://github.com/santiagojimenezv/youtube-assistant-demo.git
cd youtube-assistant
```

2. Create virtual environment and install dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install langchain-community langchain-openai langchain-text-splitters python-dotenv streamlit faiss-cpu youtube-transcript-api
```

3. Create `.env` file with your OpenAI API key
```bash
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the Streamlit app:
```bash
streamlit run main.py
```

1. Enter a YouTube URL
2. Ask a question about the video
3. Get AI-powered answers based on the video transcript

## Tech Stack

- **LangChain**: AI framework
- **OpenAI**: Language model
- **FAISS**: Vector database
- **Streamlit**: Web interface

---

# Asistente de YouTube 🎥

Una aplicación de Streamlit que responde preguntas sobre videos de YouTube usando IA.

## Instalación

1. Clona el repositorio
```bash
git clone https://github.com/santiagojimenezv/youtube-assistant-demo.git
cd youtube-assistant
```

2. Crea el entorno virtual e instala las dependencias
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install langchain-community langchain-openai langchain-text-splitters python-dotenv streamlit faiss-cpu youtube-transcript-api
```

3. Crea el archivo `.env` con tu clave API de OpenAI
```bash
OPENAI_API_KEY=tu_clave_api_aqui
```

## Uso

Ejecuta la aplicación de Streamlit:
```bash
streamlit run main.py
```

1. Ingresa una URL de YouTube
2. Haz una pregunta sobre el video
3. Obtén respuestas generadas por IA basadas en la transcripción del video

## Stack Tecnológico

- **LangChain**: Framework de IA
- **OpenAI**: Modelo de lenguaje
- **FAISS**: Base de datos vectorial
- **Streamlit**: Interfaz web

