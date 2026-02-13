# 🔬 AI Research Agent

A powerful AI research assistant built with Streamlit, LangChain, and Ollama that can search through scientific abstracts, read PDF files, and provide intelligent research insights.

## 🚀 Features

- **🔍 Knowledge Base Search**: Search through a database of scientific abstracts and research papers
- **📄 PDF Document Reading**: Extract and analyze text from PDF files
- **📝 Text Summarization**: Create concise summaries of research documents
- **🤖 Local LLM Integration**: Powered by Mistral model via Ollama
- **💬 Interactive Chat Interface**: User-friendly Streamlit web interface
- **🛠️ Tool Integration**: Intelligent tool selection based on user queries

## 🏗️ Architecture

- **Frontend**: Streamlit web application
- **LLM**: Mistral model via Ollama (local)
- **Vector Database**: FAISS for similarity search
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)
- **Knowledge Base**: MedRAG/pubmed dataset from Hugging Face

## 📋 Prerequisites

- Python 3.10+
- Ollama installed and running
- Git

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai-research-agent
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit langchain langchainhub faiss-cpu sentence-transformers openai python-dotenv
   pip install streamlit langchain langchainhub faiss-cpu sentence-transformers unstructured pdfplumber ollama
   pip install langchain-community datasets langchain-ollama
   ```

4. **Install and start Ollama**
   ```bash
   # Install Ollama (if not already installed)
   brew install ollama
   
   # Start Ollama service
   brew services start ollama
   
   # Pull the Mistral model
   ollama pull mistral
   ```

## 🚀 Quick Start

1. **Prepare the knowledge base** (optional but recommended)
   ```bash
   source venv/bin/activate
   python prepare_kb.py
   ```

2. **Run the application**
   ```bash
   source venv/bin/activate
   streamlit run app.py
   ```

3. **Open your browser**
   - Navigate to `http://localhost:8501` (or the URL shown in terminal)
   - Start asking research questions!

## 📖 Usage

### Types of Questions You Can Ask

1. **Research Questions** (triggers knowledge base search):
   - "What are the latest findings on diabetes treatment?"
   - "Tell me about cancer research breakthroughs"
   - "Search for studies on COVID-19 vaccines"

2. **PDF Analysis** (triggers PDF reading):
   - "Can you read this PDF file?"
   - "Analyze this document"
   - "Extract text from this file"

3. **Summarization** (triggers text summarization):
   - "Summarize this research paper"
   - "Give me a brief summary"
   - "Create a concise version"

4. **General Questions** (uses LLM for general responses):
   - "Tell me about AI research"
   - "What is machine learning?"
   - "Explain quantum computing"

### Example Interactions

```
User: "What are the latest findings on diabetes treatment?"
Assistant: "I found some relevant information from the knowledge base:
[Abstract content from PubMed database]
Would you like me to search for more specific information or summarize this for you?"

User: "Can you read this PDF file?"
Assistant: "I can help you read PDF files. Please provide the file path to the PDF you'd like me to analyze."

User: "Summarize this research paper"
Assistant: "I can help you summarize text. Please provide the text you'd like me to summarize."
```

## 🗂️ Project Structure

```
ai-research-agent/
├── app.py              # Main Streamlit application
├── tools.py            # Tool functions for knowledge base, PDF reading, etc.
├── prepare_kb.py       # Script to prepare knowledge base from MedRAG/pubmed dataset
├── README.md           # This file
├── requirements.txt    # Python dependencies
└── venv/              # Virtual environment (not in repo)
```

## 🔧 Configuration

### Knowledge Base
- **Dataset**: MedRAG/pubmed from Hugging Face
- **Embeddings**: all-MiniLM-L6-v2
- **Vector Store**: FAISS
- **Storage**: Local `faiss_index` folder

### Model Settings
- **LLM**: Mistral via Ollama
- **Temperature**: Default (configurable in Ollama)
- **Max Tokens**: Model default

## 🛠️ Development

### Adding New Tools

1. Add the tool function to `tools.py`
2. Update the `get_tools()` function in `app.py`
3. Add keyword detection in `process_user_input()`

### Customizing the Knowledge Base

1. Modify `prepare_kb.py` to use different datasets
2. Change the embedding model in `tools.py`
3. Adjust the FAISS index parameters

## 🐛 Troubleshooting

### Common Issues

1. **"Ollama not running"**
   ```bash
   brew services start ollama
   ollama pull mistral
   ```

2. **"Knowledge base not found"**
   ```bash
   python prepare_kb.py
   ```

3. **"Module not found" errors**
   ```bash
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Streamlit not found**
   ```bash
   source venv/bin/activate
   pip install streamlit
   ```

### Performance Tips

- Install Watchdog for better performance:
  ```bash
  xcode-select --install
  pip install watchdog
  ```

- Use GPU acceleration if available (configure in Ollama)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the LLM framework
- [Ollama](https://ollama.ai/) for local LLM hosting
- [Streamlit](https://streamlit.io/) for the web interface
- [Hugging Face](https://huggingface.co/) for the MedRAG/pubmed dataset
- [FAISS](https://github.com/facebookresearch/faiss) for vector similarity search

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Ensure all dependencies are properly installed
4. Verify Ollama is running and Mistral model is available

---

**Happy Researching! 🔬✨** 