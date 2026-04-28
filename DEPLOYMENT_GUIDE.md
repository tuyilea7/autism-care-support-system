# 🚀 FREE DEPLOYMENT GUIDE - VERCEL + RENDER

Complete guide to deploy your Autism Care Chatbot for FREE!

**Frontend:** Vercel (Free tier)  
**Backend:** Render (Free tier)  
**Total Cost:** $0/month

---

## 📊 FREE TIER LIMITS

### Vercel (Frontend)
- ✅ Unlimited bandwidth
- ✅ Unlimited deployments
- ✅ Custom domain support
- ✅ Automatic HTTPS
- ✅ Global CDN
- ⚠️ 100GB bandwidth/month (more than enough)

### Render (Backend)
- ✅ 750 hours/month (enough for 24/7)
- ✅ 512MB RAM
- ✅ Automatic HTTPS
- ✅ Custom domain support
- ⚠️ Sleeps after 15 min inactivity (wakes up in ~30 seconds)
- ⚠️ 100GB bandwidth/month

**Note:** Backend will "sleep" after 15 minutes of no requests. First request after sleep takes ~30 seconds to wake up.

---

## 🎯 DEPLOYMENT STEPS OVERVIEW

1. ✅ Prepare Backend for Render
2. ✅ Deploy Backend to Render
3. ✅ Prepare Frontend for Vercel
4. ✅ Deploy Frontend to Vercel
5. ✅ Test the Live Application

---

## 📦 STEP 1: PREPARE BACKEND FOR RENDER

### 1.1 Create `render.yaml` (Already created for you)

This file tells Render how to deploy your backend.

### 1.2 Update `requirements.txt` (Check if complete)

Make sure all dependencies are listed.

### 1.3 Update `app.py` for Production

Key changes needed:
- ✅ Enable CORS for Vercel domain
- ✅ Use environment variables
- ✅ Add health check endpoint

---

## 🚀 STEP 2: DEPLOY BACKEND TO RENDER

### 2.1 Create Render Account
1. Go to https://render.com
2. Sign up with GitHub (recommended)
3. Verify your email

### 2.2 Create New Web Service
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Select `autism-care-system` repository

### 2.3 Configure Service
```
Name: autism-care-backend
Region: Frankfurt (closest to Rwanda)
Branch: main
Root Directory: autism-care-system/backend
Runtime: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
Instance Type: Free
```

### 2.4 Add Environment Variables
```
PYTHON_VERSION=3.11
FLASK_ENV=production
```

### 2.5 Deploy
1. Click "Create Web Service"
2. Wait 5-10 minutes for first deployment
3. Copy the URL (e.g., `https://autism-care-backend.onrender.com`)

### 2.6 Test Backend
```bash
# Test health check
curl https://autism-care-backend.onrender.com/health

# Test chat endpoint
curl -X POST https://autism-care-backend.onrender.com/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "what is autism"}'
```

---

## 🎨 STEP 3: PREPARE FRONTEND FOR VERCEL

### 3.1 Update API URL in Frontend

Edit `frontend/src/App.jsx` or create `.env` file:

**Option 1: Environment Variable (Recommended)**
Create `frontend/.env.production`:
```
VITE_API_URL=https://autism-care-backend.onrender.com
```

**Option 2: Direct Update**
Update the API URL in your code to point to Render backend.

### 3.2 Create `vercel.json` (Already created for you)

This file configures Vercel deployment.

---

## 🚀 STEP 4: DEPLOY FRONTEND TO VERCEL

### 4.1 Create Vercel Account
1. Go to https://vercel.com
2. Sign up with GitHub (recommended)
3. Verify your email

### 4.2 Import Project
1. Click "Add New..." → "Project"
2. Import your GitHub repository
3. Select `autism-care-system` repository

### 4.3 Configure Project
```
Framework Preset: Vite
Root Directory: autism-care-system/frontend
Build Command: npm run build
Output Directory: dist
Install Command: npm install
```

### 4.4 Add Environment Variables
```
VITE_API_URL=https://autism-care-backend.onrender.com
```

### 4.5 Deploy
1. Click "Deploy"
2. Wait 2-3 minutes
3. Get your URL (e.g., `https://autism-care.vercel.app`)

---

## ✅ STEP 5: TEST LIVE APPLICATION

### 5.1 Test Frontend
1. Open your Vercel URL: `https://autism-care.vercel.app`
2. Check if page loads correctly
3. Try sending a message

### 5.2 Test Backend Connection
1. Send test message: "what is autism"
2. Check if response comes back
3. Try different queries

### 5.3 Test Routing Rules
1. "what is autism" → Should answer (not block)
2. "what is diabetes" → Should block
3. "child scared of noise" → Should route to sensory
4. "child crying nonstop" → Should route to meltdown

---

## ⚠️ IMPORTANT: RENDER FREE TIER LIMITATION

### The "Sleep" Issue

**Problem:** Render free tier sleeps after 15 minutes of inactivity.

**Impact:**
- First request after sleep: ~30 seconds delay
- Subsequent requests: Normal speed (~1-2 seconds)

**Solutions:**

#### Solution 1: Keep-Alive Ping (Recommended)
Add a cron job to ping your backend every 14 minutes:

**Using Cron-Job.org (Free):**
1. Go to https://cron-job.org
2. Create account
3. Add new cron job:
   - URL: `https://autism-care-backend.onrender.com/health`
   - Interval: Every 14 minutes
   - This keeps your backend awake!

#### Solution 2: Loading State in Frontend
Show "Waking up server..." message on first load.

#### Solution 3: Upgrade to Paid Plan ($7/month)
- No sleep
- 512MB RAM → 2GB RAM
- Better performance

---

## 🔧 TROUBLESHOOTING

### Issue 1: Backend Not Responding
**Check:**
1. Render logs: Dashboard → Logs
2. Check if service is running
3. Test health endpoint: `/health`

**Solution:**
- Redeploy from Render dashboard
- Check requirements.txt has all dependencies

---

### Issue 2: CORS Error
**Error:** "Access-Control-Allow-Origin"

**Solution:**
Update `app.py`:
```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["https://autism-care.vercel.app"])
```

---

### Issue 3: Model Loading Timeout
**Error:** "Application failed to respond"

**Cause:** SentenceTransformer model takes time to load

**Solution:**
1. Render free tier has 512MB RAM (should be enough)
2. Model loads on first request (takes ~30 seconds)
3. Subsequent requests are fast

---

### Issue 4: Frontend Can't Connect to Backend
**Check:**
1. Environment variable set correctly
2. Backend URL is correct
3. Backend is running (check Render dashboard)

**Solution:**
- Update `VITE_API_URL` in Vercel environment variables
- Redeploy frontend

---

## 💰 COST BREAKDOWN

### Free Tier (Current Plan)
```
Vercel Frontend:  $0/month
Render Backend:   $0/month
Domain (optional): $0/month (use .vercel.app subdomain)
─────────────────────────────
TOTAL:            $0/month ✅
```

**Limitations:**
- Backend sleeps after 15 min (30s wake-up time)
- 512MB RAM (enough for your model)
- 100GB bandwidth/month (plenty for testing)

---

### Paid Tier (If Needed Later)
```
Vercel Pro:       $20/month (optional, not needed)
Render Starter:   $7/month (no sleep, 2GB RAM)
Domain:           $12/year (optional)
─────────────────────────────
TOTAL:            $7-27/month
```

**Benefits:**
- No sleep (instant responses)
- More RAM (faster model loading)
- Better performance
- Custom domain

---

## 🎓 FOR YOUR THESIS

### Deployment Architecture

**Hosting Strategy:**
> "The application is deployed using a serverless architecture with Vercel hosting the React frontend and Render hosting the Flask backend API. This approach provides global CDN distribution, automatic HTTPS, and zero infrastructure management. The free tier provides sufficient resources for demonstration and testing purposes, with the option to scale to paid tiers for production deployment."

**Technology Stack:**
- **Frontend Hosting:** Vercel (Global CDN, automatic deployments)
- **Backend Hosting:** Render (Python runtime, automatic HTTPS)
- **Database:** SQLite (file-based, included in deployment)
- **Model:** SentenceTransformer (loaded in memory)
- **Total Cost:** $0/month (free tier)

---

## 📊 DEPLOYMENT CHECKLIST

### Pre-Deployment
- [ ] Backend code tested locally
- [ ] Frontend code tested locally
- [ ] All dependencies in requirements.txt
- [ ] Environment variables documented
- [ ] CORS configured correctly

### Backend Deployment (Render)
- [ ] Render account created
- [ ] Repository connected
- [ ] Service configured
- [ ] Environment variables set
- [ ] First deployment successful
- [ ] Health endpoint working
- [ ] Chat endpoint tested

### Frontend Deployment (Vercel)
- [ ] Vercel account created
- [ ] Repository connected
- [ ] Build settings configured
- [ ] Environment variables set
- [ ] First deployment successful
- [ ] Can access frontend URL
- [ ] Backend connection working

### Post-Deployment
- [ ] Test all routing rules
- [ ] Test pronoun adaptation
- [ ] Test emergency detection
- [ ] Test out-of-scope blocking
- [ ] Set up keep-alive ping (optional)
- [ ] Document live URLs

---

## 🌐 LIVE URLS (After Deployment)

```
Frontend: https://autism-care.vercel.app
Backend:  https://autism-care-backend.onrender.com
Health:   https://autism-care-backend.onrender.com/health
```

**Share these URLs with:**
- ✅ Your thesis advisor
- ✅ Autism Rwanda organization
- ✅ Test users in Rwanda
- ✅ Thesis committee

---

## 🚀 NEXT STEPS

1. **Deploy Backend to Render** (15 minutes)
2. **Deploy Frontend to Vercel** (10 minutes)
3. **Test Live Application** (15 minutes)
4. **Set Up Keep-Alive Ping** (5 minutes)
5. **Share URLs** (Ready to demo!)

**Total Time:** ~45 minutes to go live! 🎉

---

**Last Updated:** April 27, 2026  
**Status:** Ready for Deployment

