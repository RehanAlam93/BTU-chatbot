from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("Reading data from file....")
with open("scraped_data.txt", "r", encoding="utf-8") as f:
  raw_text = f.read()

print("Performing text chunking...")
# Split text into manageable chunks with overlap to retain context
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500, chunk_overlap=50, separators=["\n\n", "\n", " ", ""]
)
docs = text_splitter.create_documents([raw_text])
print(f"Total chunks created: {len(docs)}")

print("Loading embedding model...")
# Initialize HuggingFace embedding model for vector generation
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Building and saving vector database...")
# Generate embeddings and persist the vector store locally
vector_store = Chroma.from_documents(
    docs, embeddings, persist_directory="./chroma_db"
)

print("Success! Vector database successfully saved to './chroma_db' folder.")