import requests
from bs4 import BeautifulSoup
from app.services.document_processor import DocumentProcessor
from app.services.embedding_service import EmbeddingService

BASE_URL = "https://top-compta.fr"


def scrape_top_compta():
    """
    Scrape le site top-compta.fr et retourne les informations principales (offres, contacts, actualités).
    """
    response = requests.get(BASE_URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    # Exemple d'extraction : offres
    offres = []
    for offre in soup.select('ul > li'):  # À adapter selon la structure réelle
        offres.append(offre.get_text(strip=True))

    # Exemple d'extraction : contacts
    contacts = []
    for contact in soup.find_all(string=lambda t: '@' in t or '01 70 60 00 82' in t):
        contacts.append(contact.strip())

    # Exemple d'extraction : actualités
    actualites = []
    for actu in soup.select('.actualites, .news, .blog, .post, .entry'):  # À adapter
        actualites.append(actu.get_text(strip=True))

    return {
        'offres': offres,
        'contacts': contacts,
        'actualites': actualites
    }


def process_and_store_scraped_data():
    """
    Pipeline : scrape, chunk, embed, store dans FAISS.
    """
    data = scrape_top_compta()
    # Concaténer tous les textes extraits
    all_texts = data['offres'] + data['contacts'] + data['actualites']
    full_text = "\n".join(all_texts)
    # Chunking
    chunks = DocumentProcessor.chunk_text(full_text)
    # Embedding et stockage
    embed_service = EmbeddingService()
    embed_service.create_faiss_index(chunks)
    embed_service.save_index()
    return f"{len(chunks)} chunks scrapés, vectorisés et indexés." 