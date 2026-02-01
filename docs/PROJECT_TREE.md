# BURNOUT-X Project Structure

```
BURNOUT-X/
│
├── 📄 README.md                          # Main project documentation
├── 📄 LICENSE                            # MIT License with medical disclaimer
├── 📄 CONTRIBUTING.md                    # Contribution guidelines
├── 📄 .gitignore                         # Git ignore rules
├── 📄 docker-compose.yml                 # Docker orchestration
├── 📄 verify_setup.py                    # System verification script
├── 📄 start.bat                          # Windows quick start
├── 📄 start.sh                           # Unix/Linux quick start
│
├── 📁 backend/                           # Python FastAPI Backend
│   ├── 📁 app/
│   │   ├── 📄 __init__.py
│   │   ├── 📄 main.py                    # FastAPI application entry
│   │   ├── 📄 config.py                  # Configuration management
│   │   │
│   │   ├── 📁 models/
│   │   │   ├── 📄 __init__.py
│   │   │   └── 📄 schemas.py             # Pydantic data models
│   │   │
│   │   └── 📁 ml/
│   │       ├── 📄 __init__.py
│   │       ├── 📄 feature_engineering.py # Feature transformation
│   │       ├── 📄 model_training.py      # ML training pipeline
│   │       └── 📄 predictor.py           # Inference engine + SHAP
│   │
│   ├── 📁 models/                        # Trained ML models (generated)
│   │   ├── burnout_model_v1.0.pkl
│   │   ├── scaler_v1.0.pkl
│   │   └── model_metadata_v1.0.json
│   │
│   ├── 📁 logs/                          # Application logs (generated)
│   ├── 📁 data/                          # Data storage (generated)
│   │
│   ├── 📄 requirements.txt               # Python dependencies
│   ├── 📄 .env.example                   # Environment template
│   ├── 📄 .env                           # Environment config (user-created)
│   ├── 📄 Dockerfile                     # Backend container
│   └── 📄 train_model.py                 # Model training script
│
├── 📁 frontend/                          # React Frontend
│   ├── 📁 src/
│   │   ├── 📁 components/
│   │   │   ├── 📄 AssessmentForm.jsx     # Multi-section input form
│   │   │   ├── 📄 RiskGauge.jsx          # Circular risk gauge
│   │   │   ├── 📄 InsightsPanel.jsx      # AI insights display
│   │   │   └── 📄 SHAPVisualization.jsx  # SHAP explainability
│   │   │
│   │   ├── 📁 pages/
│   │   │   ├── 📄 LandingPage.jsx        # Hero landing page
│   │   │   └── 📄 Dashboard.jsx          # Main dashboard
│   │   │
│   │   ├── 📁 services/
│   │   │   └── 📄 api.js                 # API client (axios)
│   │   │
│   │   ├── 📄 App.jsx                    # Root component
│   │   ├── 📄 main.jsx                   # React entry point
│   │   └── 📄 index.css                  # Global styles + Tailwind
│   │
│   ├── 📁 public/                        # Static assets
│   │
│   ├── 📄 package.json                   # Node dependencies
│   ├── 📄 package-lock.json
│   ├── 📄 vite.config.js                 # Vite configuration
│   ├── 📄 tailwind.config.js             # Tailwind CSS config
│   ├── 📄 postcss.config.js              # PostCSS config
│   ├── 📄 index.html                     # HTML entry point
│   ├── 📄 .env                           # Frontend environment (user-created)
│   └── 📄 Dockerfile                     # Frontend container
│
└── 📁 docs/                              # Documentation
    ├── 📄 architecture.md                # System architecture
    ├── 📄 api_design.md                  # API specification
    ├── 📄 ui_ux_design.md                # UI/UX guidelines
    ├── 📄 business_context.md            # Business pitch & resume
    ├── 📄 ml_pipeline.md                 # ML pipeline details
    ├── 📄 deployment.md                  # Deployment guide
    └── 📄 PROJECT_SUMMARY.md             # Complete project summary
```

## File Count Summary

| Category | Count |
|----------|-------|
| **Backend Files** | 13 |
| **Frontend Files** | 16 |
| **Documentation** | 7 |
| **Root Files** | 8 |
| **Total Files** | 44+ |

## Key Directories

### `/backend/app/`
Core backend application with FastAPI routes, ML pipeline, and business logic.

### `/backend/app/ml/`
Machine learning components:
- Feature engineering (50+ features)
- Model training (XGBoost)
- Prediction engine (SHAP explainability)

### `/frontend/src/components/`
Reusable React components with Framer Motion animations and Tailwind styling.

### `/frontend/src/pages/`
Main application pages (Landing, Dashboard).

### `/docs/`
Comprehensive documentation covering architecture, API, ML pipeline, and deployment.

## Generated Directories

These directories are created automatically:

- `/backend/models/` - After running `train_model.py`
- `/backend/logs/` - When backend starts
- `/backend/venv/` - After creating virtual environment
- `/frontend/node_modules/` - After running `npm install`
- `/frontend/dist/` - After running `npm run build`

## Configuration Files

### Backend
- `.env` - Environment variables (SECRET_KEY, DATABASE_URL, etc.)
- `requirements.txt` - Python dependencies

### Frontend
- `.env` - API URL configuration
- `package.json` - Node.js dependencies
- `tailwind.config.js` - Design system tokens

## Entry Points

### Development
- **Backend**: `uvicorn app.main:app --reload`
- **Frontend**: `npm run dev`

### Production
- **Backend**: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- **Frontend**: `npm run build` → serve `dist/`

### Quick Start
- **Windows**: `start.bat`
- **Unix/Linux**: `./start.sh`
- **Docker**: `docker-compose up`

## Technology Mapping

```
Backend (Python)
├── FastAPI          → app/main.py
├── Pydantic         → app/models/schemas.py
├── XGBoost          → app/ml/model_training.py
├── SHAP             → app/ml/predictor.py
└── Feature Eng      → app/ml/feature_engineering.py

Frontend (React)
├── React            → src/App.jsx, src/pages/
├── Tailwind CSS     → tailwind.config.js, src/index.css
├── Framer Motion    → src/components/*.jsx
├── Recharts         → src/components/SHAPVisualization.jsx
└── Axios            → src/services/api.js

DevOps
├── Docker           → Dockerfile (backend, frontend)
├── Docker Compose   → docker-compose.yml
└── Scripts          → start.bat, start.sh, verify_setup.py
```

## Lines of Code Estimate

| Component | Estimated LOC |
|-----------|---------------|
| Backend (Python) | ~2,500 |
| Frontend (React) | ~2,000 |
| Documentation | ~1,500 |
| Configuration | ~500 |
| **Total** | **~6,500** |

## Dependencies Count

| Category | Count |
|----------|-------|
| Python Packages | 30+ |
| Node Packages | 15+ |
| **Total** | **45+** |

---

**Note**: This structure represents a production-ready, enterprise-grade AI system with comprehensive documentation, testing capabilities, and deployment configurations.
