from fastapi import APIRouter, HTTPException
from app.core.models import QueryRequest, ChatResponse, ErrorResponse
from app.services.chat_service import ChatService
from app.services.embedding_service import EmbeddingService
from app.services.webscraper import scrape_top_compta
from app.services.document_processor import DocumentProcessor
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

router = APIRouter()
embedding_service = EmbeddingService()

@router.post("/chat", response_model=ChatResponse, responses={400: {"model": ErrorResponse}})
async def chat(request: QueryRequest):
    try:
        # Scraping à la volée
        data = scrape_top_compta()
        all_texts = data['offres'] + data['contacts'] + data['actualites']
        full_text = "\n".join(all_texts)
        # Chunking
        chunks = DocumentProcessor.chunk_text(full_text)
        # Embedding à la volée
        model = SentenceTransformer('all-MiniLM-L6-v2')
        embeddings = model.encode(chunks, convert_to_tensor=False)
        # Recherche sémantique brute (cosine similarity)
        query_embedding = model.encode([request.question], convert_to_tensor=False)
        similarities = cosine_similarity(query_embedding, embeddings)[0]
        # Top 5 chunks
        top_k = 5
        top_indices = similarities.argsort()[-top_k:][::-1]
        relevant_chunks = [chunks[i] for i in top_indices]
        response = await ChatService.get_response(request.question, relevant_chunks)
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/scrape/top-compta")
def get_top_compta_scraping():
    """Scrape le site top-compta.fr et retourne les informations principales."""
    return scrape_top_compta() 