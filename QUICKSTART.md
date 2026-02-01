# 🚀 BURNOUT-X Quick Start Checklist

## ✅ Prerequisites Check

Before starting, make sure you have:
- [x] Python 3.10+ installed (You have 3.13.2 ✓)
- [ ] Node.js 18+ installed
- [ ] Git installed

---

## 📋 Setup Steps (Windows)

### **BACKEND SETUP**

#### 1. Install Python Dependencies
```bash
cd d:\projects\AETHER\backend
pip install -r requirements.txt
```
**Status:** ⏳ Installing...

#### 2. Create Environment File
```bash
cd d:\projects\AETHER\backend
copy .env.example .env
```

Then edit `.env` and set:
```env
SECRET_KEY=your-secret-key-here-change-this
DATABASE_URL=sqlite:///./burnout.db
```

#### 3. Train the ML Model
```bash
cd d:\projects\AETHER\backend
python train_model.py
```
**Expected output:** Model trained with 85% accuracy

#### 4. Start Backend Server
```bash
cd d:\projects\AETHER\backend
python -m uvicorn app.main:app --reload --port 8000
```
**Access:** http://localhost:8000
**API Docs:** http://localhost:8000/api/docs

---

### **FRONTEND SETUP**

#### 5. Install Node Dependencies
```bash
cd d:\projects\AETHER\frontend
npm install
```

#### 6. Start Frontend Server
```bash
cd d:\projects\AETHER\frontend
npm run dev
```
**Access:** http://localhost:3000

---

## 🎯 Quick Commands

### Start Everything (Two Terminals)

**Terminal 1 (Backend):**
```bash
cd d:\projects\AETHER\backend
python -m uvicorn app.main:app --reload
```

**Terminal 2 (Frontend):**
```bash
cd d:\projects\AETHER\frontend
npm run dev
```

---

## 🔍 Verification

Once running, verify:

1. **Backend Health Check:**
   - Open: http://localhost:8000/health
   - Should see: `{"status": "healthy", "model_loaded": true}`

2. **API Documentation:**
   - Open: http://localhost:8000/api/docs
   - Should see: Interactive Swagger UI

3. **Frontend:**
   - Open: http://localhost:3000
   - Should see: BURNOUT-X landing page with animations

---

## ⚠️ Troubleshooting

### Backend won't start
**Problem:** "Model files not found"
**Solution:** Run `python train_model.py` first

### Frontend won't start
**Problem:** "Module not found"
**Solution:** Run `npm install` in frontend directory

### Port already in use
**Problem:** "Address already in use"
**Solution:** 
- Backend: Use `--port 8001` instead
- Frontend: Will auto-select next available port

---

## 📊 Expected Timeline

- Backend dependencies: 2-3 minutes
- Model training: 1-2 minutes
- Frontend dependencies: 1-2 minutes
- **Total setup time:** ~5-7 minutes

---

## ✨ What You'll See

### Landing Page (http://localhost:3000)
- Dark background with animated particles
- Gradient "BURNOUT-X" logo
- "We don't wait for burnout. We predict it."
- Feature cards with hover effects

### Dashboard
- Multi-section assessment form
- Animated risk gauge (0-100)
- AI-generated insights
- SHAP explainability charts

---

## 🎬 Demo Flow

1. Click "Analyze Burnout Risk"
2. Fill assessment form (use sliders)
3. Click "Analyze Burnout Risk" button
4. Watch gauge animate to your risk score
5. Read AI insights and recommendations
6. Explore SHAP visualization

---

## 📞 Need Help?

If stuck:
1. Check `README.md`
2. Review `docs/deployment.md`
3. Run `python verify_setup.py`
4. Check terminal for error messages

---

**Current Status:** Backend dependencies installing...
**Next Step:** Wait for installation to complete, then run model training
