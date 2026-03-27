# Neural Networks RAG Backend

This project serves as a comprehensive backend for a Retrieval-Augmented Generation (RAG) system specialized in scraping, storing, and semantically searching through educational YouTube video transcripts related to Machine Learning and Deep Learning.

## Features & Capabilities

- **YouTube Transcript Scraping:** Automatically fetches auto-generated and manual captions from YouTube using the `youtube-transcript-api`.
- **Intelligent Text Chunking:** Breaks down large transcripts into overlapping text blocks (default chunk size: 512 characters, overlap: 50 characters) while retaining the precise original Youtube timestamps.
- **Vector Database (FAISS):** Embeds the text chunks using the lightweight and fast `sentence-transformers/all-MiniLM-L6-v2` architecture and persists them via the Meta FAISS indexing library for blazing-fast semantic search.
- **Relational Metadata Mapping (SQLite):** Leverages a local SQLite database to store exact metadata (like Video titles, Video ID, Status, Chunks mappings).
- **Asynchronous Task Processing:** Utilizes FastAPI's built-in `BackgroundTasks` to avoid freezing the system during heavy chunking, allowing the API to respond instantly.
- **"Golden Dataset" Built-In:** It possesses a pre-assembled `/evaluation/golden-set` mapping out correct AI explanations for testing validation.

## API Endpoints

### 1. General & Evaluation
- `GET /` : Information check regarding system status and standard configurations.
- `GET /evaluation/golden-set` : Returns 5 manually curated benchmark QA pairs used to accurately validate whether the RAG pipeline is working.
- `GET /api/v1/health/health` : Live check logic regarding Vectors indexing quantity and database states.

### 2. Video Processing
- `POST /api/v1/videos/seed` : Queues an initial learning process across 4 predefined educational videos (3blue1brown, CampusX, CodeWithHarry). 
- `POST /api/v1/videos/process` : Queue a targeted ID. Requires `{ "video_id": "youtubeID" }`. Processing takes place efficiently in the background.
- `GET /api/v1/videos/list` : Keep track of progress states (`"pending"` vs `"processed"`) and number of successful transcript extraction segments.

### 3. Context & Intelligent Search
- `POST /api/v1/search/semantic` : Provide a phrase and receive the exact matching Youtube video strings (and exact timestamp URL link to the video portion) where that phrase or concept occurs natively.
- `POST /api/v1/search/rag` : The core system for large language models! Retrieves and formats identically structured arrays of contexts designed perfectly to inject into LLMs like OpenAI/Gemini/Claude API prompts to complete an end-to-end question and answer cycle.

