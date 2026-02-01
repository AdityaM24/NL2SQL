# NL2SQL: AI-Powered SQL Generator

Transform natural language into optimized SQL queries with AI. NL2SQL combines Google Gemini, FastAPI, and Streamlit to make database querying accessible.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-blue.svg)

---

## What NL2SQL Does

**Input:** "Show me the top 10 highest rated movies"

**Output:** Optimized SQL query + execution results + performance recommendations

---

## Key Features

- **AI-Powered Translation** - Convert plain English to optimized SQL using Google Gemini  
- **Smart Query Execution** - Run queries safely with built-in validation  
- **Performance Analysis** - Get execution plans and indexing recommendations  
- **Interactive Web UI** - User-friendly Streamlit interface  
- **REST API Ready** - FastAPI backend for integration  
- **Query Validation** - Syntax checking before execution

---

## Quick Start

### Prerequisites

- Python 3.8+
- MySQL 8.0+
- Google Gemini API Key

### Installation

```bash
git clone https://github.com/AdityaM24/NL2SQL.git
cd NL2SQL

python -m venv venv
source venv/bin/activate  # Linux/macOS

pip install -r requirements.txt
```

### Configuration

Create a `.env` file:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=your_database
MYSQL_PORT=3306

GEMINI_API_KEY=your_gemini_api_key
```

### Launch Application

```bash
# Terminal 1 - Start API server
python -m uvicorn api_server:app --reload --host 127.0.0.1 --port 8000

# Terminal 2 - Start Streamlit UI
python -m streamlit run streamlit_app.py
```

### Access

- **Web Interface:** http://localhost:8501
- **API Documentation:** http://localhost:8000/docs

---

## Usage Examples

```
"Show me the top 10 highest rated movies"
"Find movies released after 2020 with rating above 8"
"List all movies with more than 10000 votes"
"Which movie has the highest popularity score?"
```

## Project Structure

```
NL2SQL/
├── api_server.py          # FastAPI application
├── sql_generator.py       # Core AI logic (Gemini)
├── db_connection.py       # Database connection
├── streamlit_app.py       # Streamlit interface
├── requirements.txt       # Python dependencies
├── .env                   # Environment config
└── README.md
```

---

## Author

**Aditya Mahale**

- Email: adityamahale76@gmail.com
- LinkedIn: [linkedin.com/in/adityam24](https://www.linkedin.com/in/adityam24/)
- GitHub: [github.com/AdityaM24](https://github.com/AdityaM24)

---

## License

MIT License - see [LICENSE](LICENSE) for details.
