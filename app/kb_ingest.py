# kb_ingest.py
import os
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from .config import CHROMA_DIR

def ingest_docs():
    docs_dir = "/app/docs"
    loaders = []

    # txt/md
    loaders.append(DirectoryLoader(docs_dir, glob="**/*.txt", loader_cls=TextLoader, show_progress=True))
    loaders.append(DirectoryLoader(docs_dir, glob="**/*.md", loader_cls=TextLoader, show_progress=True))

    # pdf
    pdf_files = []
    for root, _, files in os.walk(docs_dir):
        for f in files:
            if f.lower().endswith(".pdf"):
                pdf_files.append(os.path.join(root, f))
    for pdf in pdf_files:
        loaders.append(PyPDFLoader(pdf))

    documents = []
    for loader in loaders:
        try:
            documents.extend(loader.load())
        except Exception as e:
            print("Erro loader:", e)

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    splits = splitter.split_documents(documents)

    vectordb = Chroma(collection_name="alivee_kb",
                      embedding_function=FastEmbedEmbeddings(),
                      persist_directory=CHROMA_DIR)
    vectordb.add_documents(splits)
    vectordb.persist()
    print(f"Ingestão concluída. Total chunks: {len(splits)}")

if __name__ == "__main__":
    ingest_docs()
