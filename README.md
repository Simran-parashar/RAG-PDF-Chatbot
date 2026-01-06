## 📄PDF Chatbot using RAG (Retrieval-Augmented Generation)

A ChatGPT-like AI chatbot that allows users to upload a PDF document and ask questions about its content.
The chatbot retrieves relevant information from the document using FAISS vector search and generates answers using a local LLM, without relying on paid APIs.

## 🚀 Features

 📂 Upload any PDF document

🧩 Automatically splits text into meaningful chunks

🧠 Converts text into vector embeddings using Sentence Transformers

⚡ Fast similarity search using FAISS

🤖 Local LLM-based answer generation (FLAN-Alpaca)

💬 ChatGPT-style conversational UI using Streamlit

🔒 No paid APIs required (optional OpenAI support available)

# 🛠️ Tech Stack
Component	Technology
Frontend	Streamlit
Embeddings	Sentence Transformers (all-MiniLM-L6-v2)
Vector DB	FAISS
LLM	FLAN-Alpaca (Hugging Face)
PDF Parsing	PyPDF
Language	Python
📁 Project Structure
RAG-Chatbot/
│
├── main.py              # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                 # API keys (ignored by Git)
├── .gitignore           # Files ignored by Git
├── README.md            # Project documentation
└── venv/                # Virtual environment (ignored)

# ⚙️ Setup Instructions (Local)
1️⃣ Clone the repository
git clone https://github.com/your-username/RAG-Chatbot.git
cd RAG-Chatbot

2️⃣ Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ (Optional) Add OpenAI API key

Create a .env file:

OPENAI_API_KEY=your_api_key_here


⚠️ Not required if using local embeddings & local LLM

5️⃣ Run the app
streamlit run main.py


Open in browser:

http://localhost:8501

## 💬 How It Works (RAG Flow)

User uploads a PDF

Text is extracted and chunked

Each chunk is converted into embeddings

FAISS stores and searches vectors

Relevant chunks are retrieved

LLM generates an answer based on context

📌 Example Use Cases

Resume / LinkedIn profile Q&A

Study notes assistant

Research paper chatbot

Company policy assistant

Documentation Q&A bot

# 🧠 Learning Outcomes

Hands-on RAG implementation

Vector databases (FAISS)

Embeddings & similarity search

LLM prompting

Streamlit UI design

Real-world AI system design


👩‍💻 Author

Simran Kumari
Aspiring AI / ML Engineer
📍 India

⭐ If you like this project

 Give it a ⭐ on GitHub!