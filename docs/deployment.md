# BURNOUT-X Deployment Guide

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Production Deployment](#production-deployment)
4. [Environment Configuration](#environment-configuration)
5. [Monitoring & Logging](#monitoring--logging)

---

## Local Development

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 15+ (optional for full features)
- Redis 7+ (optional for caching)

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your configuration
# Minimum required:
# - SECRET_KEY (generate with: openssl rand -hex 32)
# - DATABASE_URL (or use SQLite for dev)

# Train initial model
python train_model.py

# Start API server
uvicorn app.main:app --reload --port 8000
```

**Verify Backend:**
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/api/docs
- Health Check: http://localhost:8000/health

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env file (optional)
echo "VITE_API_URL=http://localhost:8000" > .env

# Start development server
npm run dev
```

**Verify Frontend:**
- App: http://localhost:3000

---

## Docker Deployment

### Quick Start with Docker Compose

```bash
# From project root
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

**Services:**
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

### Individual Container Build

**Backend:**
```bash
cd backend
docker build -t burnout-x-backend .
docker run -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  -e DATABASE_URL=postgresql://... \
  burnout-x-backend
```

**Frontend:**
```bash
cd frontend
docker build -t burnout-x-frontend .
docker run -p 3000:3000 \
  -e VITE_API_URL=http://localhost:8000 \
  burnout-x-frontend
```

---

## Production Deployment

### Option 1: Cloud Platform (Recommended)

#### Backend (FastAPI)

**Deployment Platforms:**
- **Railway**: One-click deploy, auto-scaling
- **Render**: Free tier available, easy setup
- **AWS ECS/Fargate**: Enterprise-grade, full control
- **Google Cloud Run**: Serverless, pay-per-use

**Example: Render**
1. Create new Web Service
2. Connect GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables
6. Deploy

#### Frontend (React)

**Deployment Platforms:**
- **Vercel**: Optimized for React, instant deploys
- **Netlify**: Free tier, CDN included
- **AWS S3 + CloudFront**: Scalable, low-cost
- **GitHub Pages**: Free, simple (static only)

**Example: Vercel**
1. Install Vercel CLI: `npm i -g vercel`
2. From frontend directory: `vercel`
3. Follow prompts
4. Set environment variable: `VITE_API_URL=https://your-backend.com`

### Option 2: Kubernetes (Enterprise)

**Prerequisites:**
- Kubernetes cluster (GKE, EKS, AKS)
- kubectl configured
- Docker images pushed to registry

**Deployment:**
```bash
# Apply Kubernetes manifests
kubectl apply -f k8s/

# Check status
kubectl get pods
kubectl get services

# View logs
kubectl logs -f deployment/burnout-x-backend
```

**k8s/backend-deployment.yaml:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: burnout-x-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: burnout-x-backend
  template:
    metadata:
      labels:
        app: burnout-x-backend
    spec:
      containers:
      - name: backend
        image: your-registry/burnout-x-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: burnout-x-secrets
              key: secret-key
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1000m"
---
apiVersion: v1
kind: Service
metadata:
  name: burnout-x-backend
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 8000
  selector:
    app: burnout-x-backend
```

---

## Environment Configuration

### Backend (.env)

**Required:**
```env
SECRET_KEY=your-super-secret-key-change-in-production
DATABASE_URL=postgresql://user:pass@host:5432/dbname
```

**Optional:**
```env
# Application
ENVIRONMENT=production
DEBUG=False

# Security
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=https://your-frontend.com,https://www.your-frontend.com

# Redis (for caching)
REDIS_URL=redis://localhost:6379/0

# Monitoring
LOG_LEVEL=INFO
ENABLE_METRICS=True
```

### Frontend (.env)

```env
VITE_API_URL=https://api.burnout-x.com
```

---

## Monitoring & Logging

### Application Logs

**Backend:**
- Logs stored in `logs/` directory
- Format: JSON structured logs
- Rotation: Daily, 30-day retention

**Access logs:**
```bash
tail -f backend/logs/burnout-x_$(date +%Y-%m-%d).log
```

### Health Checks

**Backend Health Endpoint:**
```bash
curl http://localhost:8000/health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00",
  "model_loaded": true
}
```

### Metrics (Prometheus)

**Exposed Metrics:**
- Request count
- Response time (p50, p95, p99)
- Error rate
- Model inference latency

**Prometheus Config:**
```yaml
scrape_configs:
  - job_name: 'burnout-x'
    static_configs:
      - targets: ['localhost:8000']
```

### Alerting

**Critical Alerts:**
- API error rate > 5%
- Response time p95 > 1s
- Model prediction failures
- Database connection errors

**Example Alert (Prometheus):**
```yaml
groups:
  - name: burnout-x
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        annotations:
          summary: "High error rate detected"
```

---

## Performance Optimization

### Backend

1. **Model Caching**
   - Load model once at startup
   - Cache SHAP explainer

2. **Database Connection Pooling**
   - Pool size: 10
   - Max overflow: 20

3. **Redis Caching**
   - Cache frequent predictions
   - TTL: 5 minutes

### Frontend

1. **Code Splitting**
   - Lazy load routes
   - Dynamic imports for heavy components

2. **Asset Optimization**
   - Image compression
   - Font subsetting
   - Minification

3. **CDN Deployment**
   - Serve static assets from CDN
   - Enable gzip/brotli compression

---

## Security Checklist

- [ ] Change default SECRET_KEY
- [ ] Use HTTPS in production
- [ ] Enable CORS only for trusted origins
- [ ] Set secure cookie flags
- [ ] Implement rate limiting
- [ ] Regular dependency updates
- [ ] Database backups configured
- [ ] Secrets stored in environment variables (not code)
- [ ] API authentication enabled
- [ ] Input validation on all endpoints

---

## Troubleshooting

### Backend won't start

**Issue:** Model files not found
```
Solution: Run `python train_model.py` to generate initial model
```

**Issue:** Database connection error
```
Solution: Check DATABASE_URL in .env, ensure PostgreSQL is running
```

### Frontend can't connect to API

**Issue:** CORS errors
```
Solution: Add frontend URL to CORS_ORIGINS in backend .env
```

**Issue:** API URL incorrect
```
Solution: Check VITE_API_URL in frontend .env
```

### Model predictions failing

**Issue:** Feature mismatch
```
Solution: Retrain model with current feature engineering pipeline
```

---

## Scaling Considerations

### Horizontal Scaling

**Backend:**
- Stateless design allows multiple instances
- Use load balancer (nginx, AWS ALB)
- Session storage in Redis (not in-memory)

**Database:**
- Read replicas for analytics
- Connection pooling
- Query optimization

### Vertical Scaling

**When to scale up:**
- CPU usage > 70% sustained
- Memory usage > 80%
- Response time degradation

**Resource recommendations:**
- Small: 1 CPU, 2GB RAM (< 100 users)
- Medium: 2 CPU, 4GB RAM (< 1000 users)
- Large: 4 CPU, 8GB RAM (< 10000 users)

---

## Backup & Recovery

### Database Backups

**Automated:**
```bash
# Daily backup script
pg_dump $DATABASE_URL > backup_$(date +%Y%m%d).sql
```

**Restore:**
```bash
psql $DATABASE_URL < backup_20240115.sql
```

### Model Versioning

- Keep last 5 model versions
- Tag with training date
- Store in S3/GCS for redundancy

---

## Support

For deployment issues:
- GitHub Issues: https://github.com/your-org/burnout-x/issues
- Email: support@burnout-x.ai
- Documentation: https://docs.burnout-x.ai
