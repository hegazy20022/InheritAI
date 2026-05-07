import re
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import os

def clean_arabic_text(text):
    tashkeel_pattern = re.compile(r"[\u064B-\u0652]")
    text = re.sub(tashkeel_pattern, "", text)
    text = re.sub(r"[^\u0621-\u064A\s\n]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

class RAGService:
    def __init__(self):
        self.docs_path = "data/moarith_cleaned.txt"
        self.persist_directory = "./chroma_db"
        self.embeddings = HuggingFaceEmbeddings(model_name="intfloat/multilingual-e5-small")
        self.vector_store = None

    def initialize_rag(self):
        if os.path.exists(self.persist_directory):
            print("Loading existing vector database...")
            self.vector_store = Chroma(
                persist_directory=self.persist_directory, 
                embedding_function=self.embeddings
            )
        else:
            print("Building new vector database with cleaned text...")
            if not os.path.exists(self.docs_path):
                print(f"Error: {self.docs_path} not found!")
                return
            with open(self.docs_path, "r", encoding="utf-8") as f:
                raw_text = f.read()
            cleaned_text = clean_arabic_text(raw_text)
            temp_path = "data/moarith_temp_cleaned.txt"
            with open(temp_path, "w", encoding="utf-8") as f:
                f.write(cleaned_text)
                
            loader = TextLoader(temp_path, encoding="utf-8")
            documents = loader.load()
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=400, 
                chunk_overlap=80,
                separators=["\n", " ", ""]
            )
            chunks = text_splitter.split_documents(documents)       
            self.vector_store = Chroma.from_documents(
                documents=chunks,
                embedding=self.embeddings,
                persist_directory=self.persist_directory
            )
            if os.path.exists(temp_path):
                os.remove(temp_path)
                
            print(f"Vector database saved to {self.persist_directory} successfully!")

    def search(self, query):
        if not self.vector_store:
            self.initialize_rag()
        
        if not self.vector_store:
            return []
        query_text = f"query: {query}"
        return self.vector_store.similarity_search(query_text, k=5)

rag_service = RAGService()
