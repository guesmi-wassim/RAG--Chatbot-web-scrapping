import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from colorama import Fore, Style, init
from app.api.routes import router, embedding_service
from app.services.document_processor import DocumentProcessor
from app.core.config import API_HOST, API_PORT, CORS_ORIGINS

# Initialize colorama
init(autoreset=True)

# Create FastAPI app
app = FastAPI(title="Salambo HR Chatbot")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(router)

# Startup event
@app.on_event("startup")
async def startup_event():
    print(f"{Fore.YELLOW}Initializing chatbot...")
    
    # Load or create index
    if not embedding_service.load_index():
        print(f"{Fore.YELLOW}Creating new index...")
        chunks = DocumentProcessor.load_documents()
        embedding_service.create_faiss_index(chunks)
        embedding_service.save_index()
    
    print(f"{Fore.CYAN}{Style.BRIGHT}=== Salambo HR Chatbot is ready! ===")

if __name__ == "__main__":
    uvicorn.run("main:app", host=API_HOST, port=API_PORT, reload=True) 