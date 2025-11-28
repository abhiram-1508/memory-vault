# Personal Notes Memory Vault

A lightweight web application for storing and searching through personal notes using natural language queries. Perfect for organizing study materials, research papers, and personal knowledge base.

## Features

- 📝 Upload and store text notes and PDFs
- 🔍 Semantic search using natural language
- � Responsive design that works on all devices
- 🔒 Simple authentication system

## Tech Stack

- **Frontend**: Next.js 14 with TypeScript and Tailwind CSS
- **Backend**: FastAPI with Python
- **Vector Database**: Qdrant (for semantic search)
- **Authentication**: JWT-based

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.10+
- Docker (for Qdrant database)

### Installation

1. Clone the repository
2. Install frontend dependencies:
   ```bash
   cd frontend
   npm install
   ```
3. Install backend dependencies:
   ```bash
   cd ../backend
   pip install -r requirements.txt
   ```
4. Set up environment variables (see `.env.example` files in both frontend and backend directories)

### Running the Application

1. Start Qdrant in Docker:
   ```bash
   docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant
   ```

2. Start the backend:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

3. Start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

## Project Structure

```
.
├── backend/               # FastAPI backend
│   ├── app/               # Application code
│   │   ├── core/          # Core functionality
│   │   ├── models/        # Database models
│   │   ├── routes/        # API routes
│   │   └── services/      # Business logic
│   ├── tests/             # Backend tests
│   ├── main.py            # FastAPI application entry point
│   └── requirements.txt   # Python dependencies
│
├── frontend/              # Next.js frontend
│   ├── app/               # Next.js app directory
│   ├── components/        # Reusable components
│   ├── lib/               # Utility functions
│   └── public/            # Static files
│
└── docker/                # Docker configurations
```

## Environment Variables

### Backend (`.env`)
```
DATABASE_URL=postgresql://user:password@localhost:5432/notes_db
QDRANT_URL=http://localhost:6333
OPENAI_API_KEY=your_openai_api_key
SECRET_KEY=your_secret_key
```

### Frontend (`.env.local`)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your_nextauth_secret
```

## Deployment

### Option 1: Local Development

1. Clone the repository
2. Install dependencies:
   ```bash
   # Backend
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   
   # Frontend
   cd ../frontend
   npm install
   ```
3. Start the services:
   ```bash
   # In one terminal (backend)
   cd backend
   uvicorn app.main:app --reload
   
   # In another terminal (frontend)
   cd frontend
   npm run dev
   ```

### Option 2: Docker (Recommended)

```bash
docker-compose up --build
```

### Production Deployment

1. **Vercel + Railway**:
   - Frontend: Deploy to Vercel
   - Backend: Deploy to Railway
   - Database: Use Railway's PostgreSQL
   - Vector DB: Deploy Qdrant separately

2. **Render**:
   - Deploy both frontend and backend as separate services
   - Use Render's PostgreSQL for the database
   - Deploy Qdrant as a separate service

## License

MIT
