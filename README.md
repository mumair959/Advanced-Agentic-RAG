# Advanced Agentic RAG System

## Overview

This project implements an **Advanced Agentic Retrieval-Augmented Generation (RAG)** system with a modular architecture. It combines multiple data sources (MySQL database, PDF documents, and general knowledge) with intelligent routing to provide context-aware responses. The system features a React-based frontend for user interaction and a FastAPI backend handling authentication, caching, and AI-powered question answering.

The agentic component automatically determines the most appropriate data source for each query using a combination of rule-based logic and LLM-based classification, making it adaptable to various types of questions.

## Features

- **Multi-Source RAG**: Supports MySQL database queries, PDF document search, and general knowledge retrieval
- **Agentic Routing**: Intelligent decision-making to route queries to the appropriate data source
- **Streaming Responses**: Real-time streaming of AI-generated answers
- **Authentication**: JWT-based user authentication
- **Caching**: Redis-based caching for embeddings, responses, and conversation history
- **Memory Management**: Persistent conversation history per user
- **Vector Search**: FAISS-powered similarity search for efficient retrieval
- **Local LLM**: Uses Ollama for running language models locally
- **Modern UI**: Clean React interface with real-time chat functionality

## Architecture

### Backend Architecture

The backend is built with FastAPI and follows a modular structure:

```
backend/
├── main.py                 # FastAPI application entry point
├── api/
│   └── routes.py          # API endpoints (/login, /rag/chat)
├── core/
│   └── security.py        # JWT token creation/verification
├── data/
│   └── db/
│       └── mysql.py       # MySQL database connection
├── models/
│   └── request.py         # Pydantic request models
├── rag/
│   ├── agentic_rag.py     # Main agentic routing logic
│   ├── mysql_rag.py       # MySQL-based RAG
│   ├── pdf_rag.py         # PDF document RAG
│   └── simple_rag.py      # General knowledge RAG
└── services/
    ├── cache.py           # Redis caching service
    ├── embeddings.py      # Sentence-transformer embeddings
    ├── llm.py             # Ollama LLM service
    └── memory.py          # Conversation memory management
```

### Frontend Architecture

The frontend is a React application built with Vite:

```
frontend/
├── src/
│   ├── App.jsx            # Main application component
│   ├── api.js             # API client functions
│   ├── components/
│   │   ├── Chat.jsx       # Chat interface component
│   │   ├── Login.jsx      # Login form component
│   │   └── Message.jsx     # Message display component
│   └── styles.css         # Application styles
├── package.json           # Dependencies and scripts
└── vite.config.js         # Vite configuration
```

### Data Flow

1. **User Authentication**: User logs in via frontend, receives JWT token
2. **Query Submission**: User submits question through chat interface
3. **Agentic Routing**: Backend analyzes question and routes to appropriate RAG module:
   - **MySQL RAG**: For database-related queries (orders, customers, sales)
   - **PDF RAG**: For document-based questions
   - **Simple RAG**: For general knowledge queries
4. **Context Retrieval**: Relevant data is retrieved using vector similarity search
5. **Answer Generation**: LLM generates response using retrieved context and conversation history
6. **Streaming Response**: Answer is streamed back to frontend in real-time
7. **Caching & Memory**: Responses and conversation history are cached for performance

## How It Works

### Agentic RAG Process

The system uses a two-stage routing approach:

1. **Rule-Based Filtering**: Questions containing keywords like "order", "customer", "sale" are automatically routed to MySQL RAG
2. **LLM Classification**: For other questions, a lightweight LLM classifies the query into:
   - `mysql`: Database-related questions
   - `pdf`: Document questions
   - `simple`: General knowledge

### RAG Modules

- **MySQL RAG**: 
  - Retrieves database schema
  - Executes SQL queries based on question keywords
  - Returns structured data for context

- **PDF RAG**:
  - Processes PDF documents into text chunks
  - Creates vector embeddings for semantic search
  - Retrieves relevant document sections

- **Simple RAG**:
  - Maintains a knowledge base of general facts
  - Uses vector similarity to find relevant information
  - Provides context for general questions

### Caching Strategy

- **Embeddings**: Cached for 1 hour to avoid recomputation
- **Database Schema**: Cached for 1 hour
- **Responses**: Cached for 5 minutes based on question hash
- **Conversation History**: Maintained per user in Redis

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- MySQL Server
- Redis Server
- Ollama (with llama3.2:1b model)

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv myenv
   myenv\Scripts\activate  # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MySQL database**:
   - Create a database and tables (customers, orders, etc.)
   - Update connection details in `data/db/mysql.py`

5. **Set up Redis**:
   - Ensure Redis is running on localhost:6379

6. **Install Ollama and model**:
   ```bash
   ollama pull llama3.2:1b
   ```

7. **Add sample PDF**:
   - Place a PDF file named `sample.pdf` in `backend/data/` directory

8. **Run the backend**:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm run dev
   ```

4. **Access the application**:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000

### Default Credentials

- Email: admin@test.com
- Password: 123456

## Workflows

### Development Workflow

1. **Backend Development**:
   - Make changes to Python files
   - Test with `uvicorn main:app --reload`
   - Use FastAPI's automatic documentation at http://localhost:8000/docs

2. **Frontend Development**:
   - Make changes to React components
   - Use `npm run dev` for hot reloading
   - Check browser console for errors

3. **Database Updates**:
   - Modify MySQL schema
   - Clear Redis cache for schema updates
   - Test queries in MySQL RAG module

### Testing Workflow

1. **API Testing**:
   - Use FastAPI docs for endpoint testing
   - Test authentication flow
   - Verify streaming responses

2. **RAG Testing**:
   - Test different question types
   - Verify routing decisions
   - Check context retrieval accuracy

3. **Integration Testing**:
   - Test full chat flow
   - Verify caching behavior
   - Test conversation memory

### Deployment Workflow

1. **Backend Deployment**:
   - Build production requirements
   - Configure production database
   - Set up Redis in production
   - Deploy FastAPI app with uvicorn/gunicorn

2. **Frontend Deployment**:
   - Build production bundle: `npm run build`
   - Serve static files with nginx/apache
   - Configure CORS for production domain

3. **Infrastructure Setup**:
   - Set up MySQL and Redis servers
   - Configure Ollama for production
   - Set up monitoring and logging

## Future Additions

### Short-term Improvements

- **Enhanced Routing**: Implement more sophisticated routing with confidence scores
- **Multi-modal Support**: Add support for images and other document types
- **Advanced Caching**: Implement cache invalidation strategies and distributed caching
- **Error Handling**: Add comprehensive error handling and retry mechanisms
- **Logging**: Implement structured logging for debugging and monitoring

### Medium-term Features

- **User Management**: Multi-user support with role-based access
- **Custom Knowledge Bases**: Allow users to upload and manage their own documents
- **Hybrid Search**: Combine keyword and semantic search for better retrieval
- **Model Selection**: Support for multiple LLM models with automatic selection
- **Analytics Dashboard**: Track usage, performance, and user interactions

### Long-term Vision

- **Multi-agent System**: Implement multiple specialized agents for different domains
- **Federated Learning**: Enable distributed training and knowledge sharing
- **Real-time Collaboration**: Support for multi-user conversations and shared knowledge
- **API Integrations**: Connect with external APIs and data sources
- **Mobile Application**: Native mobile apps for iOS and Android
- **Enterprise Features**: Audit logs, compliance features, and enterprise integrations

### Technical Enhancements

- **Performance Optimization**: Implement async processing and optimize vector operations
- **Scalability**: Add support for distributed databases and load balancing
- **Security**: Implement OAuth, API rate limiting, and data encryption
- **Monitoring**: Add metrics collection, alerting, and performance monitoring
- **Testing**: Comprehensive unit and integration test suites
