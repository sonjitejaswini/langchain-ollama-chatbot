# 🤖 LangChain PDF based Ollama Chatbot

A simple AI chatbot built using **Python, LangChain, Ollama, and Streamlit**.  
The application uses the Llama 2 language model locally through Ollama and provides a simple web-based chat interface.

## 🚀 Features

- Interactive chatbot interface using Streamlit
- Local LLM inference using Ollama
- Llama 2 language model
- LangChain prompt templates
- LangChain output parsing
- Simple and easy-to-use interface

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain Core
- LangChain Ollama
- Ollama
- Llama 2
- Streamlit

## 📁 Project Structure

```text
langchain-ollama-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env

1. Clone the repository
git clone https://github.com/YOUR_USERNAME/langchain-ollama-chatbot.git
cd langchain-ollama-chatbot
2. Create a virtual environment
python -m venv .venv
3. Activate the virtual environment

Windows PowerShell:

.\.venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
🦙 Setup Ollama

Install Ollama from the official website:

https://ollama.com/

After installation, download the Llama 2 model:

ollama pull llama2

Check that the model is installed:

ollama list

You should see llama2 in the list.

▶️ Run the Application

Start the Streamlit application:

streamlit run app.py

The chatbot will open in your browser.

💡 How It Works

The application follows this basic LangChain pipeline:

User Question
      ↓
ChatPromptTemplate
      ↓
ChatOllama
      ↓
Llama 2
      ↓
StrOutputParser
      ↓
Response

The user's question is inserted into the prompt and passed to the locally running Llama 2 model through Ollama.

📌 Example

Enter a question such as:

What is machine learning?

The chatbot processes the question using Llama 2 and displays the generated response.

🔮 Future Improvements
Add conversation memory
Add streaming responses
Improve the user interface
Add multiple model selection
Add chat history
Add LangSmith monitoring and evaluation
Add document-based question answering (RAG)
👩‍💻 Author

Tejaswini Sonji

⭐ If you find this project useful, consider giving the repository a star!


### Then upload the README to GitHub

After saving `README.md`, run:

```powershell
git add README.md
git commit -m "Add README"
git push
