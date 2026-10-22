import os
os.environ["ANONYMIZED_TELEMETRY"] = "False"  # Disable telemetry warnings
# Import dotenv to load environment variables
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
import streamlit as st

# Load environment variables from the .env file
load_dotenv()

# Web App Page Configuration
st.set_page_config(
    page_title="BTU Custom Chatbot", page_icon="🤖", layout="centered"
)

st.title("🤖 Bikaner Technical University RAG Chatbot")
st.write(
    "This chatbot will answer your questions based on the BTU website and"
    " scraped data."
)

# Securely retrieve Groq API Key from environment variables
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
  st.error("GROQ_API_KEY not found! Please check your .env file.")
  st.stop()


# Load Embeddings and Vector DB with caching for efficiency
@st.cache_resource
def load_vector_db():
  embeddings = HuggingFaceEmbeddings(
      model_name="sentence-transformers/all-MiniLM-L6-v2"
  )
  vector_store = Chroma(
      persist_directory="./chroma_db", embedding_function=embeddings
  )
  return vector_store


vector_store = load_vector_db()
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# Initialize Groq LLM
llm = ChatGroq(
    groq_api_key=groq_api_key, model_name="openai/gpt-oss-120b", temperature=0.1
)

# Initialize Chat Session State
if "messages" not in st.session_state:
  st.session_state.messages = []

# Display previous chat messages from history
for message in st.session_state.messages:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

# Capture user query from chat input
if user_query := st.chat_input("Ask anything about BTU..."):
  st.session_state.messages.append({"role": "user", "content": user_query})
  with st.chat_message("user"):
    st.markdown(user_query)

  with st.chat_message("assistant"):
    with st.spinner("Thinking..."):
      try:
        # Retrieve relevant documents from the vector database
        relevant_docs = retriever.invoke(user_query)
        context = "\n\n".join([doc.page_content for doc in relevant_docs])

        # Default message if context is missing or empty
        if not context.strip():
          answer = "I couldn't find information regarding this on the website."
        else:
          # Construct prompt for context-aware generation
          prompt_text = (
              "You are an AI assistant. Answer the user's question accurately"
              f" based ONLY on the following context.\nContext:\n{context}\n\nUser"
              f" Question: {user_query}\nAnswer:"
          )

          # Get response from Groq LLM
          response = llm.invoke(prompt_text)

          # Handle the response object safely (string or content attribute)
          if hasattr(response, "content"):
            answer = response.content
          else:
            answer = str(response)

        st.markdown(answer)
        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

      except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        st.error(error_msg)
        st.session_state.messages.append(
            {"role": "assistant", "content": error_msg}
        )