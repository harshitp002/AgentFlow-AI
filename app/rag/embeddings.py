from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.config import GOOGLE_API_KEY

embeddings = GoogleGenerativeAIEmbeddings(
    # model="models/embedding-001",
    model="gemini-embedding-2-preview",
    google_api_key=GOOGLE_API_KEY,
)

# from langchain_huggingface import HuggingFaceEmbeddings

# embeddings = HuggingFaceEmbeddings(
#     model_name="all-MiniLM-L6-v2"
# )
