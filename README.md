# Medical Device Inventory System

<div align="center">

![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)
![React](https://img.shields.io/badge/React-18+-61DAFB.svg)

**A comprehensive medical device inventory management system built with FastAPI and React.**

</div>

---

## ✨ Features

- 📦 Real-time inventory tracking for medical devices
- 🔍 Advanced search, filter, and categorization
- 📊 Dashboard with analytics and reporting
- 🔔 Low-stock alerts and expiry notifications
- 👥 Role-based access control (Admin / Staff / Viewer)
- 📋 Audit logs for compliance (FDA / ISO 13485)
- 🔌 **Dynamic Database Routing**: On-the-fly switching between MySQL, Apache Doris, and PostgreSQL from the UI, with an SQLite default fallback.
- 🧠 **Dynamic AI Skills Configuration**: Enable/disable AI tools or perform prompt-tuning (changing descriptions) in real-time without restarting services.
- 🐳 Docker-ready for easy deployment


---

## 🏗️ Architecture

```
medical-device-inventory-system/
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── api/v1/          # REST API routes
│   │   ├── core/            # Config, security, dependencies
│   │   ├── models/          # SQLAlchemy ORM models
│   │   ├── schemas/         # Pydantic request/response schemas
│   │   └── services/        # Business logic layer
│   └── tests/               # Pytest test suite
├── frontend/                 # React + TypeScript frontend
│   └── src/
│       ├── components/      # Reusable UI components
│       ├── pages/           # Page-level components
│       ├── hooks/           # Custom React hooks
│       ├── services/        # API client (axios)
│       └── types/           # TypeScript type definitions
├── docs/                    # Project documentation
├── .github/workflows/       # GitHub Actions CI/CD
├── docker-compose.yml       # Production compose
└── docker-compose.dev.yml   # Development compose
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (optional)

### Option 1: Docker (Recommended)

```bash
git clone https://github.com/xiaoyan5686670/medical-device-inventory-system.git
cd medical-device-inventory-system
cp backend/.env.example backend/.env
docker-compose up -d
```

Open http://localhost:3000 (LAN: use your machine IP, e.g. http://192.168.x.x:3000)

### Option 2: Local Development

**Backend Setup:**

1. Navigate to backend directory and create virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate       # Windows: venv\Scripts\activate
   ```
2. Install all required dependencies (including `passlib`, `python-jose`, `sse-starlette`, `httpx`, etc.):
   ```bash
   pip install -r requirements-dev.txt
   ```
3. Copy environment configuration and update settings:
   ```bash
   cp .env.example .env
   ```
4. Run migrations/start FastAPI server (it will automatically seed the default admin account: `admin` / `admin123`):
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

API docs will be available at: http://localhost:8000/docs

**AI Copilot Setup (Ollama):**

The AI Copilot requires an Ollama server to run. You can run it locally or configure a remote IP:
1. **Local Installation**: Download and install [Ollama](https://ollama.com).
2. **Download Model**: Run the following command to download the Qwen2.5 model:
   ```bash
   ollama pull qwen2.5:7b
   ```
3. **Configure Connection**: If using a remote Ollama server, update `OLLAMA_BASE_URL` in `backend/.env` to point to the server's IP address (default is `http://localhost:11434`).

**Frontend Setup:**

```bash
cd frontend
npm install
npm run dev
```

The application will be running at: http://localhost:3000 (LAN: `http://<your-ip>:3000`, login: `admin` / `admin123`)


---

## 📖 Documentation

- [Architecture Overview](docs/architecture.md)
- [API Reference](docs/api-reference.md)
- [Contributing Guide](CONTRIBUTING.md)

---

## 🧪 Testing

```bash
# Backend
cd backend && pytest --cov=app tests/

# Frontend
cd frontend && npm test
```

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feat/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **Apache License 2.0** — see the [LICENSE](LICENSE) file for details.
