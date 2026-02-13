# app.py
import streamlit as st
from langchain_ollama import OllamaLLM
from langchain.tools import Tool
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from tools import search_knowledge_base, read_pdf_file, summarize_text, search_knowledge_base_with_sources
import os
import re

# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize the local LLM from Ollama
@st.cache_resource
def get_llm():
    try:
        llm = OllamaLLM(model="mistral")
        return llm
    except Exception as e:
        st.error(f"Error initializing Ollama LLM: {str(e)}")
        st.info("Please ensure Ollama is running and the mistral model is available.")
        return None

# Define the tools the agent can use
def get_tools():
    tools = {
        "search_knowledge_base": search_knowledge_base,
        "read_pdf_file": read_pdf_file,
        "summarize_text": lambda text: summarize_text(get_llm(), text)
    }
    return tools

# Define the agent's prompt
def get_prompt():
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful AI research assistant with access to a knowledge base of scientific abstracts and research tools. 

Your capabilities include:
- Searching through a database of scientific abstracts and research papers
- Reading and extracting text from PDF files
- Summarizing research documents and papers

When answering questions:
1. If asked about medical, scientific, or research topics, mention that you can search the knowledge base
2. If users want to analyze PDF files, mention that you can read PDF files
3. If users want summaries, mention that you can summarize text
4. Provide helpful and informative responses while maintaining scientific accuracy

Always be clear about your capabilities and offer to use the available tools when appropriate."""),
        ("human", "{input}")
    ])
    return prompt

# Function to process user input and use tools when needed
def process_user_input(user_input: str, llm, tools):
    """Process user input and use tools when appropriate."""
    
    # Check if user wants to search knowledge base
    if any(keyword in user_input.lower() for keyword in ['search', 'find', 'research', 'study', 'abstract', 'paper', 'medical', 'scientific']):
        try:
            result = tools["search_knowledge_base"](user_input)
            if result and "Error" not in result and "not available" not in result:
                return f"I found some relevant information from the knowledge base:\n\n{result}\n\nWould you like me to search for more specific information or summarize this for you?"
        except Exception as e:
            return f"I tried to search the knowledge base but encountered an error: {str(e)}"
    
    # Check if user wants to read a PDF file
    if any(keyword in user_input.lower() for keyword in ['pdf', 'file', 'document', 'read']):
        return "I can help you read PDF files. Please provide the file path to the PDF you'd like me to analyze."
    
    # Check if user wants to summarize text
    if any(keyword in user_input.lower() for keyword in ['summarize', 'summary', 'brief', 'concise']):
        return "I can help you summarize text. Please provide the text you'd like me to summarize."
    
    # Default response using LLM
    try:
        prompt = get_prompt()
        chain = LLMChain(llm=llm, prompt=prompt)
        response = chain.run(input=user_input)
        return response
    except Exception as e:
        return f"Error generating response: {str(e)}"

# Initialize components
llm = get_llm()
if llm is None:
    st.error("Failed to initialize LLM. Please check Ollama installation.")
    st.stop()

tools = get_tools()

# Streamlit UI
st.title("🔬 AI Research Agent")
st.markdown("Ask research questions and get answers from our scientific knowledge base!")

# Sidebar
with st.sidebar:
    st.header("📚 Knowledge Base Status")
    
    # Check if knowledge base exists
    if os.path.exists("faiss_index"):
        st.success("✅ Knowledge base loaded")
        st.info("Ready to search scientific abstracts")
    else:
        st.warning("⚠️ Knowledge base not found")
        st.info("Run prepare_kb.py to create the knowledge base")
    
    st.header("🤖 Model Info")
    st.info(f"Model: Mistral (via Ollama)")
    
    st.header("🛠️ Available Tools")
    st.markdown("""
    - **Search Knowledge Base**: Find scientific abstracts
    - **Read PDF Files**: Extract text from PDFs
    - **Summarize Text**: Create concise summaries
    """)
    
    st.header("💡 Usage Tips")
    st.markdown("""
    - Ask about medical/scientific topics to search the knowledge base
    - Mention 'PDF' or 'file' to read documents
    - Ask for 'summaries' to get concise versions
    """)

# Chat interface
st.header("💬 Research Chat")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask a research question..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Processing your request..."):
            try:
                response = process_user_input(prompt, llm, tools)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.markdown(response)
                
            except Exception as e:
                error_msg = f"Error generating response: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Clear chat button
if st.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun() 