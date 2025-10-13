
# 🎓 TeachPal  
### _Accelerating Educators with AI to Accelerate Education_

TeachPal is an **AI-powered teaching assistant** that helps educators design lesson plans, create assessments, and understand curriculum topics aligned with Nigeria’s new educational framework.  
Built with **Streamlit**, **Google Gemini**, and **Retrieval-Augmented Generation (RAG)**, it provides teachers with context-aware, ready-to-use materials, even offline.

---

## 🚀 Features

- 💬 **AI Teaching Assistant (Chat)** – Ask curriculum-based questions and get contextual answers.  
- 📝 **Lesson Plan Generator** – Automatically generate structured, curriculum-aligned lesson plans.  
- 📊 **Assessment Builder** – Create quizzes and formative assessments instantly.  
- 🌍 **Multilingual Support** – Interact in English, Hausa, Yoruba, or Igbo.  
- 🧠 **Retrieval-Augmented Generation (RAG)** – Ensures responses are grounded in the official Nigerian curriculum.  
- 💾 **Offline-Ready Exports** – Download your lesson or quiz as PDF or Word for offline use.  

---

## 🧱 System Architecture

TeachPal follows a modular five-layer architecture:

1. **User Interface Layer** – Built in Streamlit, featuring Home (Chat), Lesson Planner, and Quiz Builder tabs.  
2. **Core Logic Layer** – Python modules that handle AI prompts, curriculum ingestion, and structured content generation.  
3. **AI Processing Layer** – Uses Google Gemini (`gemini-2.5-flash`) for fast, accurate natural language responses.  
4. **Data Retrieval (RAG) Layer** – Employs ChromaDB for semantic search across curriculum PDFs.  
5. **Export Layer (Offline Support)** – Converts generated outputs into downloadable PDF and Word files for offline teaching.


---

## 🧩 Folder Structure

```

EducatorAI/
│
├── app.py                  # Main Streamlit app
├── chat.py                 # Chat interface logic
├── lesson_plan.py          # Lesson generation UI
├── assessment.py           # Assessment builder UI
│
├── core/
│   ├── chatbot.py          # Gemini-based chatbot logic
│   ├── lesson_generator.py # Lesson plan generator
│   ├── quiz_generator.py   # Assessment generator
│   ├── rag_retrieval.py    # Curriculum retrieval via ChromaDB
│
├── data/
│   ├── translations.py     # Multi-language dictionary
│   ├── curriculum/         # Curriculum PDFs (NERDC aligned)
│   ├── chroma_db/          # Vector embeddings database
│
├── utils/
│   ├── download_pdf_and_word.py  # PDF/DOCX export helpers
│   └── download.py
│
├── assets/
│   ├── styles.css          # UI styling for Streamlit
│
├── .env                    # API keys and environment settings
├── requirements.txt        # Python dependencies
└── README.md

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone 
````

### 2️⃣ Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate       # For macOS/Linux
.venv\Scripts\activate          # For Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set your environment variables

Create a `.env` file in the root directory:

```bash
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 5️⃣ Run the app

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. **Teachers interact** with TeachPal via a friendly chat interface or form inputs.
2. **Core logic** prepares structured prompts and retrieves curriculum snippets from ChromaDB.
3. **Google Gemini** processes the request, generating context-aware content.
4. **Outputs** are rendered in Streamlit and can be **exported to PDF/Word** for offline classroom use.

---

## 📦 Dependencies

* [Streamlit](https://streamlit.io) – UI framework
* [Google Gemini API](https://ai.google.dev) – Core AI model
* [ChromaDB](https://docs.trychroma.com) – Vector store for RAG
* [FPDF2](https://pypi.org/project/fpdf2/) – PDF generation
* [python-docx](https://pypi.org/project/python-docx/) – Word export
* [streamlit-extras](https://github.com/arnaudmiribel/streamlit-extras) – Navigation utilities
* [dotenv](https://pypi.org/project/python-dotenv/) – Environment variable management

---

## 🌐 Future Enhancements

* 🔊 Voice-based question support.
* 📈 Analytics dashboard for lesson tracking.
* 🧩 LMS integration (Google Classroom, Canvas).
* 🤖 Offline inference using local LLMs (e.g., Phi-3, Mistral).
* 🪶 Editable lesson templates and AI content refinement tools.


## 🧾 License

This project is licensed under the **MIT License**.
See the [LICENSE](LICENSE) file for details.

---

## 💡 Acknowledgements

* [NERDC Nigeria](https://nerdc.gov.ng) – Official curriculum resources.
* [Google AI Studio](https://ai.google.dev) – Model access.
* [Streamlit Community](https://discuss.streamlit.io) – Developer tools and plugins.

---

## ✨ About

**TeachPal** is part of an ongoing initiative to empower educators in resource-limited contexts through AI.
By combining curriculum alignment, AI generation, and offline readiness, TeachPal makes quality teaching materials accessible to every teacher, anytime, anywhere.

