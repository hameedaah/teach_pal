# TeachPal

**Curriculum-grounded AI teaching assistant for Nigerian educators**

TeachPal is a generative AI application designed to support teachers with curriculum-aligned lesson planning, assessment creation and educational questions. It combines retrieval-augmented generation (RAG), Google Gemini and a Streamlit interface to provide context-aware teaching materials that can be exported for offline classroom use.

## Features

- **AI teaching assistant:** Ask curriculum-related questions through a conversational interface.
- **Lesson planner:** Generate structured lesson plans based on curriculum context and user inputs.
- **Assessment builder:** Create quizzes and formative assessments.
- **Multilingual support:** Interact in English, Hausa, Yoruba and Igbo.
- **Curriculum retrieval:** Retrieve relevant curriculum passages from a ChromaDB vector store to provide context for generation.
- **Document export:** Download generated materials as PDF or Word documents for offline use.

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Application logic and AI integration |
| Streamlit | Web interface |
| Google Gemini | Language model and content generation |
| ChromaDB | Vector storage and semantic retrieval |
| FPDF2 | PDF generation |
| python-docx | Word document export |
| python-dotenv | Environment configuration |

## System architecture

```mermaid
flowchart TD
    A[Educator] --> B[Streamlit interface]
    B --> C[Chat, lesson planner or assessment builder]
    C --> D[Prompt preparation]
    D --> E[ChromaDB curriculum retrieval]
    F[Curriculum documents] --> E
    E --> G[Google Gemini with retrieved context]
    G --> H[Generated teaching materials]
    H --> I[Streamlit display]
    H --> J[PDF and Word export]
```

## How it works

1. A teacher enters a question or specifies requirements for a lesson or assessment.
2. The application retrieves relevant curriculum content using semantic search.
3. The retrieved passages and user request provide context for the Gemini model.
4. Generated content is displayed in the application.
5. Teachers can download supported outputs and use them without an internet connection.


## Application screenshots

### AI Teaching Assistant
![Chat](docs/images/Home_Interface.png)

### Lesson Planner In Yoruba
![Lesson Planner in Yoruba](docs/images/Lesson-Plan-Generator-Yoruba.png)

### Assessment Builder
![Assessment Builder](docs/images/Quiz-Builder-Interface.png)
## Project structure

```text
teach_pal/
├── app.py                     # Main Streamlit application
├── chat.py                    # Chat interface
├── lesson_plan.py             # Lesson planning interface
├── assessment.py              # Assessment builder interface
├── core/
│   ├── chatbot.py             # Gemini chatbot logic
│   ├── lesson_generator.py    # Lesson generation
│   ├── quiz_generator.py      # Quiz generation
│   └── rag_retrieval.py       # Curriculum retrieval
├── auth/                      # Authentication-related modules
├── data/
│   ├── translations.py        # Multilingual resources
│   ├── curriculum/            # Curriculum documents
│   └── chroma_db/              # Vector database
├── utils/
│   ├── download_pdf_and_word.py
│   └── download.py
├── assets/                    # Application styling and assets
├── fonts/
├── .streamlit/                # Streamlit configuration
├── .gitignore
├── requirements.txt
├── packages.txt
├── LICENSE
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/hameedaah/teach_pal.git
cd teach_pal
```

### 2. Set up a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a local `.env` file in the project root:

```dotenv
GOOGLE_API_KEY=your_gemini_api_key_here
```

Use your own API key. Do not commit real credentials or Streamlit secrets to version control.

Ensure the required curriculum documents and ChromaDB resources are available at the locations expected by the retrieval module before running the application. Use only materials you are authorised to access and distribute.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit.

## Limitations and future work

- Content generation using the Gemini API requires internet access and valid credentials.
- Downloaded documents can be used offline; the current application does not provide offline LLM inference.
- Retrieval quality depends on the available curriculum documents and vector index.
- Generated lesson plans and assessments should be verified for accuracy, curriculum alignment and suitability before classroom use.

Future enhancements could include systematic evaluation of retrieval quality and multilingual outputs, editable lesson templates, voice input, integrations with learning management systems and offline inference with local models.

## Author

**Hameedat Abdussalam** — [GitHub](https://github.com/hameedaah)

Project focused on applied generative AI, information retrieval and educational technology.

## Licence

The repository includes an MIT licence. See [LICENSE](LICENSE) for the terms. Third-party curriculum materials and services may be subject to separate terms.

## Acknowledgements

- Nigerian Educational Research and Development Council (NERDC) — curriculum resources.
- Google AI Studio — Gemini model access.
- Streamlit and ChromaDB — application and retrieval tools.
