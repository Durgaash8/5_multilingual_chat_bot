# 5_multilingual_chat_bot


A **Multilingual Chatbot** capable of understanding and responding in multiple languages (English, Hindi, Spanish, French) using **language detection**, **translation**, and **intent-based responses**.

---

##  Features

- **Multilingual Support:**  
  Detects language of user input and responds in the same language.

- **Intent Recognition:**  
  Uses JSON-based intents to generate contextually appropriate responses.

- **Translation Powered:**  
  Uses `facebook/m2m100_418M` model from Hugging Face Transformers for translation between languages.

- **Interactive Interface:**  
  Streamlit-based web app for live chatbot interaction.

- **Extensible:**  
  Easy to add new intents, languages, or improve response generation logic.

---

##  Project Structure
multilingual_chat_bot/
├─ app/
│ └─ streamlit_app.py # Streamlit GUI app
├─ data/
│ └─ intents.json # Intents dataset
├─ notebooks/
│ ├─ 01_language_pipeline.ipynb # Language detection & translation tests
│ └─ 02_integration_tests.ipynb # Chatbot integration tests
├─ src/
│ ├─ chatbot.py # Main MultilingualChatbot class
│ ├─ language_detector.py # Language detection module
│ ├─ response_generator.py # Intent-based response generator
│ └─ translator.py # Translation module
├─ requirements.txt # Python dependencies
└─ README.md # Project documentation


---

## 🛠 Installation

1. **Clone the repository**


git clone <your-repo-link>
cd multilingual_chat_bot


Create virtual environment

python -m venv venv
source venv/bin/activate       # Linux / Mac
venv\Scripts\activate          # Windows


Install dependencies

pip install -r requirements.txt

##  Usage
1. Run Streamlit Chatbot GUI
python -u app/streamlit_app.py


Open the displayed link (usually http://localhost:8501) in your browser.

Type messages in English, Hindi, Spanish, or French.

Chatbot will detect the language, process the intent, and respond in the same language.

2. Test in Jupyter Notebooks

Language pipeline tests:
notebooks/01_language_pipeline.ipynb

Integration tests:
notebooks/02_integration_tests.ipynb

## How it Works

Language Detection:
Detects language using langdetect.

Translation:
If input is not in English, translates to English using M2M100 model.

Response Generation:
Generates intent-based responses from data/intents.json.

Back Translation:
If input was translated, converts the response back to original language.

##  Dependencies

Python 3.10+

transformers

torch

langdetect

streamlit

(All listed in requirements.txt)

##  Example

User (Hindi):

आप कैसे हैं?


Bot Response:

मैं ठीक हूँ! आप कैसे हैं?


User (Spanish):

¿Cómo estás?


Bot Response:

Estoy bien, ¿y tú?

##  Contribution

Fork the repo

Create a branch (git checkout -b feature-name)

Make changes

Commit (git commit -m "Add new feature")

Push (git push origin feature-name)

Create a Pull Request


##  License




## Future Improvements

Integrate LLM-based response generation for dynamic answers.

Add more languages.

Add context-aware conversation memory.

Deploy as web API using FastAPI or Flask.
