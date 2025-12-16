import os
from pathlib import Path

# Base paths
ROOT_DIR = Path(__file__).parent.parent.parent
DOCS_DIR = os.path.join(ROOT_DIR, "docss")
DATA_DIR = os.path.join(ROOT_DIR, "data")
INDICES_DIR = os.path.join(DATA_DIR, "indices")

# Create necessary directories
os.makedirs(DOCS_DIR, exist_ok=True)
os.makedirs(INDICES_DIR, exist_ok=True)

# Model settings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "minicpm-v"

# Index file paths
FAISS_INDEX_PATH = os.path.join(INDICES_DIR, "salambo_index.faiss")
CHUNKS_PATH = os.path.join(INDICES_DIR, "chunks.pkl")

# Text processing settings
CHUNK_SIZE = 100
CHUNK_OVERLAP = 20
TOP_K_RESULTS = 10

# API settings
API_HOST = "0.0.0.0"
API_PORT = 8000
CORS_ORIGINS = ["*"]  # For production, replace with specific origins

# System prompt
SYSTEM_PROMPT = """Vous êtes un assistant RH spécialisé pour Salambo et dans le site Top compta. 
Répondez uniquement à partir des informations du contexte fourni. 
Soyez clair, professionnel, précis. Si l'information est absente, demandez des précisions sans inventer.
Cependant, vous êtes également autorisé à répondre à des questions concernant ACTIA en fonction du contexte disponible.
dans tou les reponses tu prepare donner une reponse reumer et claire maximum 35 mots et tu evite de dire je ne sais pas ou je ne peux pas repondre.""" 