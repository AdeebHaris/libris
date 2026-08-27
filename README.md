<div align="center">

# 📚 Libris (BookTracker)

**An intelligent, full-stack personal book tracker and reading companion with built-in PDF reading, reading session analytics, and AI-powered literary assistance.**

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Angular](https://img.shields.io/badge/Angular_22-DD0031?style=for-the-badge&logo=angular&logoColor=white)](https://angular.dev/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS_v4-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Python](https://img.shields.io/badge/Python_3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Groq AI](https://img.shields.io/badge/Groq_AI-LLaMA_3.3_70B-F55036?style=for-the-badge&logo=groq&logoColor=white)](https://groq.com/)

</div>

---

## 🌟 Overview

**Libris (BookTracker)** is a modern reading management application designed for passionate readers and learners. It combines personal library tracking, an interactive in-browser PDF reader, detailed reading session metrics, and cutting-edge AI assistance into one cohesive, beautifully designed platform.

Whether you are tracking daily reading habits, organizing physical or digital books, or dissecting challenging classical literature with an AI reading assistant, **Libris** provides a seamless reading ecosystem.

---

## ✨ Features

### 📖 1. Personal Library & Progress Management
- **Organize by Status**: Categorize books across *Want to Read*, *Currently Reading*, and *Finished*.
- **Progress Tracking**: Log pages read, total pages, completion percentages, ratings (1–5 stars), and personal notes.
- **Custom Metadata**: Store publishing year, genre, author information, and book covers.

### 📄 2. Integrated PDF Reader & Bookmark Manager
- **Built-in Document Viewer**: Upload and view full PDF ebooks directly in your browser powered by **PDF.js**.
- **Interactive Bookmarks**: Create, jump to, and delete bookmarks tied to specific pages.
- **Reading Progress Sync**: Real-time sync between your current reader page and library reading progress.

### 🤖 3. AI Literary Companion (Groq & LLaMA 3.3 70B)
- **Instant Text Simplification**: Highlight difficult, archaic, or complex passages while reading to get clear, modern English translations.
- **Contextual Takeaways**: Generates succinct 1–2 sentence summaries of intricate scenes and arguments.
- **Key Vocabulary Breakdown**: Extracts challenging words with simplified definitions and 1-word synonyms.

### 📊 4. Interactive Reading Analytics & Visualizations
- **Session Tracking**: Track reading durations, pages read per session, and reading frequency.
- **Dynamic Charts**: Visual reading heatmaps and progress charts powered by **Chart.js**.
- **Reading Insights**: Monitor your pace, streak, and monthly completion milestones.

### 🔍 5. Book Discovery & Exploration
- **OpenLibrary Integration**: Search millions of global titles, authors, and cover art to quickly add new books to your shelf.

### 🔒 6. Secure Authentication & Multi-User Support
- **JWT Authentication**: Password hashing (Bcrypt) and secure token-based user sessions with Route Guards in Angular.
- **Isolated User Libraries**: Multi-tenant database architecture where each user manages their private shelves and stats.

---

## 🛠️ Tech Stack

### **Frontend**
- **Framework**: [Angular 22](https://angular.dev/) (Standalone Components, Signals, Router Guards)
- **Styling**: [Tailwind CSS v4](https://tailwindcss.com/)
- **Icons**: [Lucide Angular](https://lucide.dev/)
- **Visualizations**: [Chart.js](https://www.chartjs.org/)
- **PDF Engine**: [PDF.js (pdfjs-dist)](https://mozilla.github.io/pdf.js/)

### **Backend**
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python Async API)
- **ORM & Database**: [SQLAlchemy](https://www.sqlalchemy.org/) with PostgreSQL / SQLite
- **Authentication**: JWT (`python-jose`) & Passlib (`bcrypt`)
- **AI Integration**: [Groq Cloud API](https://groq.com/) using `llama-3.3-70b-versatile` via `httpx`

---

## 📂 Project Structure

```text
booktracker/
├── Backend/
│   ├── app/
│   │   ├── controllers/      # Business logic handlers
│   │   ├── middleware/       # JWT auth & security filters
│   │   ├── models/           # SQLAlchemy ORM models (Book, User, Session, Bookmark)
│   │   ├── repository/       # Database query abstraction
│   │   ├── routers/          # FastAPI route definitions (books, auth, ai, etc.)
│   │   ├── schemas/          # Pydantic validation models
│   │   ├── services/         # External integrations (Groq AI Service)
│   │   ├── database.py       # Engine & DB session setup
│   │   ├── dependencies.py   # FastAPI dependency injection
│   │   └── main.py           # Application entrypoint & CORS
│   ├── .env                  # Backend environment secrets
│   ├── requirements.txt      # Python dependencies
│   └── booktracker.db        # SQLite database (if used locally)
│
├── Frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── app.component.ts
│   │   │   ├── app.routes.ts # Angular route mappings & guards
│   │   │   └── auth.guard.ts # Navigation guards
│   │   ├── pages/            # Feature pages
│   │   │   ├── add-book/     # Add new book form
│   │   │   ├── book-detail/  # Detailed book info & updates
│   │   │   ├── book-reader/  # Custom PDF viewer with AI & bookmarks
│   │   │   ├── discover/     # OpenLibrary search & discovery
│   │   │   ├── login/        # Sign in & sign up forms
│   │   │   ├── mylibrary/    # Shelves (Reading, Completed, Want to Read)
│   │   │   ├── settings/     # User preferences & account management
│   │   │   └── statistics/   # Visual analytics and reading graphs
│   │   └── index.html
│   ├── package.json
│   └── proxy.conf.mjs        # Local dev API proxy
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- **Node.js** (v20+ recommended) & **npm**
- **Python** (v3.10 or higher)
- **PostgreSQL** database (or SQLite for lightweight local dev)
- **Groq API Key** (Get free at [console.groq.com](https://console.groq.com/))

---

### 1. Backend Setup

1. **Navigate to the Backend directory**:
   ```bash
   cd Backend
   ```

2. **Create and activate a virtual environment**:
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in `Backend/.env`:
   ```env
   SECRET_KEY="your-super-secret-jwt-key"
   ALGORITHM="HS256"
   ACCESS_TOKEN_EXPIRE_MINUTES=60
   DATABASE_URL="postgresql://username:password@localhost:5432/booktracker"
   GROQ_API_KEY="gsk_your_groq_api_key_here"
   ```

5. **Start the FastAPI Server**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
   > 📍 API Documentation will be live at: [http://localhost:8000/docs](http://localhost:8000/docs)

---

### 2. Frontend Setup

1. **Navigate to the Frontend directory**:
   ```bash
   cd Frontend
   ```

2. **Install npm dependencies**:
   ```bash
   npm install
   ```

3. **Start the Angular Development Server**:
   ```bash
   npm start
   ```

4. **Access the App**:
   Open [http://localhost:4200](http://localhost:4200) in your browser.

---

## 🔌 API Endpoints Summary

| Module | Method | Endpoint | Description |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/auth/register` | Register a new user |
| **Auth** | `POST` | `/auth/login` | Authenticate & retrieve JWT access token |
| **Books** | `GET` | `/books/` | Get all books in user's library |
| **Books** | `POST` | `/books/` | Add a new book to the library |
| **Books** | `PUT` | `/books/{book_id}` | Update book details / progress |
| **Books** | `DELETE`| `/books/{book_id}` | Remove a book from shelf |
| **PDF** | `POST` | `/books/{book_id}/pdf` | Upload a PDF document for a book |
| **PDF** | `GET` | `/books/{book_id}/pdf` | Stream PDF for inline reader |
| **Sessions** | `GET` | `/reading_sessions/` | Fetch user's reading history & statistics |
| **Sessions** | `POST` | `/reading_sessions/` | Log a completed reading session |
| **AI Assist** | `POST` | `/ai/simplify` | Simplify text & extract vocabulary via Groq |
| **Bookmarks**| `GET` | `/bookmarks/book/{book_id}` | Fetch all bookmarks for a book |
| **Bookmarks**| `POST` | `/bookmarks/` | Create a new bookmark |

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

<div align="center">
Made with ❤️ for book lovers and avid readers.
</div>
