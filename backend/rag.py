import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

class StudyBuddyRAG:
    def __init__(self):
        self.vector_store_path = "./chroma_db"
        self.embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.vector_store = None
        self.llm = ChatOllama(model="llama3.2:1b") # User can swap this
        self.retriever = None
        self.chain = None
        
        # Initialize vector store if it exists
        if os.path.exists(self.vector_store_path):
            self.vector_store = Chroma(
                persist_directory=self.vector_store_path,
                embedding_function=self.embedding_model
            )
            self.retriever = self.vector_store.as_retriever()
            self._setup_chain()

    def ingest_pdf(self, file_path: str) -> int:
        """
        Loads a PDF, splits it, and adds it to the vector store.
        Returns the number of chunks added.
        """
        loader = PyPDFLoader(file_path)
        pages = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(pages)
        
        if self.vector_store is None:
            self.vector_store = Chroma.from_documents(
                documents=splits,
                embedding=self.embedding_model,
                persist_directory=self.vector_store_path
            )
        else:
            self.vector_store.add_documents(splits)
            
        self.retriever = self.vector_store.as_retriever()
        self._setup_chain()
        
        return len(splits)

    def _setup_chain(self):
        template = """Answer the question based only on the following context:
{context}

Question: {question}

Answer:"""
        prompt = ChatPromptTemplate.from_template(template)
        
        self.chain = (
            {"context": self.retriever, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )

    def ask(self, query: str) -> str:
        if not self.chain:
            return "Please upload a document first."
        
        return self.chain.invoke(query)
