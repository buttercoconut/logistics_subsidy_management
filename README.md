# Logistics Subsidy Management

## Overview
- **Goal**: Automate the logistics subsidy application and approval process, providing a web interface for companies to apply and receive subsidies.
- **Key Features**:
  1. Company information management
  2. Subsidy application submission
  3. Approval/denial workflow
  4. Subsidy disbursement tracking

## Tech Stack
- **Backend**: FastAPI (Python 3.11), SQLAlchemy, PostgreSQL
- **Frontend**: Vue 3 (TypeScript), Vite, Axios
- **Deployment**: Docker, Docker Compose
- **CI/CD**: GitHub Actions

## Directory Structure
```
logistics_subsidy_management/
├─ backend/
│  ├─ app/
│  │  ├─ api/
│  │  │  └─ subsidy_application.py
│  │  ├─ models/
│  │  │  └─ company.py
│  │  ├─ services/
│  │  │  └─ subsidy_application_service.py
│  │  └─ main.py
│  └─ Dockerfile
├─ frontend/
│  ├─ src/
│  │  ├─ components/
│  │  │  └─ SubsidyApplicationForm.vue
│  │  ├─ App.vue
│  │  ├─ main.ts
│  │  └─ router/
│  │     └─ index.ts
│  └─ Dockerfile
└─ docker-compose.yml
```
```

## Getting Started
### Backend
```bash
cd backend
docker build -t subsidy-backend .
docker run -p 8000:8000 subsidy-backend
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Testing
- Backend: Use `pytest` for API and service logic tests.
- Frontend: Use `@vue/test-utils` and `jest` for component tests.

## Contributing
- Run `pre-commit` hooks before submitting a PR.
- Update documentation and tests alongside code changes.

---

> This README provides a concise overview and quick start guide for the project.
```
