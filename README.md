# Salambo HR Chatbot

A chatbot system that uses document embeddings and LLM to answer HR-related questions.

## Project Structure
```
.
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   └── models.py
│   ├── services/
│   │   ├── document_processor.py
│   │   ├── embedding_service.py
│   │   └── chat_service.py
│   └── utils/
│       └── helpers.py
├── docss/
├── data/
│   └── indices/
├── main.py
└── requirements.txt
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Place your documents in the `docss` folder

3. Run the application:
```bash
python main.py
```

The API will be available at `http://localhost:8000` 