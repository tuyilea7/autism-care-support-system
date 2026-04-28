# ⚡ QUICK DEPLOY GUIDE

**Email:** tuyilea7@gmail.com  
**Time:** 30 minutes  
**Cost:** $0

---

## 🚀 3 SIMPLE STEPS

```
1. GitHub  →  Push your code
2. Render   →  Deploy backend
3. Vercel   →  Deploy frontend
```

---

## STEP 1: GITHUB (5 min)

```bash
cd autism-care-system
git init
git add .
git commit -m "Production ready"
git remote add origin https://github.com/YOUR_USERNAME/autism-care-chatbot.git
git push -u origin main
```

✅ Code is on GitHub!

---

## STEP 2: RENDER (15 min)

### Sign Up
1. Go to https://render.com
2. Sign up with Google (tuyilea7@gmail.com)

### Deploy Backend
1. New + → Web Service
2. Connect GitHub → Select `autism-care-chatbot`
3. Settings:
   ```
   Name: autism-care-backend
   Region: Frankfurt
   Root Directory: backend
   Build: pip install -r requirements.txt
   Start: gunicorn app:app --bind 0.0.0.0:$PORT
   ```
4. Environment Variables:
   ```
   PYTHON_VERSION = 3.11
   JWT_SECRET = (Generate)
   ```
5. Click "Create Web Service"
6. Wait 10 minutes
7. Copy URL: `https://autism-care-backend.onrender.com`

✅ Backend is live!

---

## STEP 3: VERCEL (10 min)

### Sign Up
1. Go to https://vercel.com
2. Sign up with Google (tuyilea7@gmail.com)

### Deploy Frontend
1. Add New → Project
2. Import `autism-care-chatbot`
3. Settings:
   ```
   Framework: Vite
   Root Directory: frontend
   Build: npm run build
   Output: dist
   ```
4. Environment Variable:
   ```
   VITE_API_URL = https://autism-care-backend.onrender.com
   ```
5. Click "Deploy"
6. Wait 3 minutes
7. Get URL: `https://autism-care-chatbot.vercel.app`

✅ Frontend is live!

---

## 🧪 TEST IT

Open: `https://autism-care-chatbot.vercel.app`

Test messages:
1. "what is autism" → Should answer ✅
2. "what is diabetes" → Should block ✅
3. "child scared of noise" → Sensory guidance ✅
4. "child crying nonstop" → Meltdown guidance ✅

---

## 🎉 DONE!

Your app is live at:
```
https://autism-care-chatbot.vercel.app
```

Share with:
- Thesis advisor
- Autism Rwanda
- Test users

---

## 📞 NEED HELP?

Check `DEPLOY_NOW.md` for detailed instructions and troubleshooting.

