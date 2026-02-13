# tools.py
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS
import pdfplumber
import os

# Initialize the local knowledge base for searching
def initialize_knowledge_base(index_folder="faiss_index"):
    """Initialize the knowledge base from saved FAISS index."""
    try:
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        if os.path.exists(index_folder):
            vectorstore = FAISS.load_local(index_folder, embeddings)
            print(f"Knowledge base loaded from '{index_folder}'")
            return vectorstore
        else:
            print(f"Knowledge base not found at '{index_folder}'. Please run prepare_kb.py first.")
            return None
    except Exception as e:
        print(f"Error loading knowledge base: {str(e)}")
        return None

def search_knowledge_base(query: str, vectorstore=None, k=3) -> str:
    """Searches the local knowledge base for scientific abstracts."""
    if vectorstore is None:
        vectorstore = initialize_knowledge_base()
        if vectorstore is None:
            return "Knowledge base not available. Please run prepare_kb.py first."
    
    try:
        docs = vectorstore.similarity_search(query, k=k)
        if docs:
            # Return the content of the most relevant document
            return docs[0].page_content
        else:
            return "No relevant documents found."
    except Exception as e:
        return f"Error searching knowledge base: {str(e)}"

def search_knowledge_base_with_sources(query: str, vectorstore=None, k=3):
    """Searches the knowledge base and returns documents with metadata."""
    if vectorstore is None:
        vectorstore = initialize_knowledge_base()
        if vectorstore is None:
            return []
    
    try:
        docs = vectorstore.similarity_search_with_score(query, k=k)
        return docs
    except Exception as e:
        print(f"Error searching knowledge base: {str(e)}")
        return []

def read_pdf_file(file_path: str) -> str:
    """Reads and extracts text from a local PDF file."""
    if not os.path.exists(file_path):
        return f"Error: File '{file_path}' not found."
    
    try:
        with pdfplumber.open(file_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip() if text else "No text extracted from PDF."
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def summarize_text(llm, text: str, max_length: int = 500) -> str:
    """Summarizes a block of text using the local LLM."""
    if not text or len(text.strip()) == 0:
        return "No text provided for summarization."
    
    try:
        prompt_template = """Summarize the following text in a concise manner (max {max_length} characters):

Text: {text}

Summary:"""
        
        chain = LLMChain(
            llm=llm, 
            prompt=PromptTemplate.from_template(prompt_template)
        )
        result = chain.run(text=text, max_length=max_length)
        return result.strip()
    except Exception as e:
        return f"Error summarizing text: {str(e)}"

def extract_text_from_file(file_path: str) -> str:
    """Extract text from various file formats."""
    if not os.path.exists(file_path):
        return f"Error: File '{file_path}' not found."
    
    file_extension = file_path.lower().split('.')[-1]
    
    if file_extension == 'pdf':
        return read_pdf_file(file_path)
    else:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            return f"Error reading file: {str(e)}" 