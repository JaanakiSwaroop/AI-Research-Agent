# prepare_kb.py
import pandas as pd
from langchain.docstore.document import Document
from langchain.embeddings import SentenceTransformerEmbeddings
from langchain.vectorstores import FAISS
from datasets import load_dataset
import os

def prepare_knowledge_base(dataset_name="MedRAG/pubmed", index_folder='faiss_index'):
    """
    Prepare knowledge base from MedRAG/pubmed dataset.
    
    Args:
        dataset_name (str): Hugging Face dataset name
        index_folder (str): Folder to save the FAISS index
    """
    try:
        # Load the MedRAG/pubmed dataset
        print(f"Loading dataset: {dataset_name}...")
        ds = load_dataset(dataset_name)
        
        # Convert dataset to documents
        documents = []
        for split in ds.keys():
            print(f"Processing {split} split...")
            for item in ds[split]:
                # Extract abstract text from the dataset
                if 'abstract' in item and item['abstract']:
                    documents.append(Document(page_content=item['abstract']))
                elif 'text' in item and item['text']:
                    documents.append(Document(page_content=item['text']))
        
        if not documents:
            print("No valid abstracts found in the dataset.")
            return None
        
        print(f"Created {len(documents)} documents from abstracts.")
        
        # Create the embeddings and vector store
        print("Creating embeddings and FAISS index...")
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        vectorstore = FAISS.from_documents(documents, embeddings)
        
        # Save the vector store locally
        vectorstore.save_local(index_folder)
        print(f"Knowledge base created and saved to '{index_folder}' folder.")
        
        return vectorstore
        
    except Exception as e:
        print(f"Error preparing knowledge base: {str(e)}")
        return None

if __name__ == "__main__":
    # Run the knowledge base preparation
    prepare_knowledge_base() 