# 🚀 Deployment TLDR - Rizz Meter + Lie Detector

## Quick Deploy to Railway (5 minutes)

### 1. Push to GitHub
```bash
cd rizz-meter-app
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### 2. Deploy on Railway
1. Go to [railway.app](https://railway.app)
2. Click **New Project** → **Deploy from GitHub repo**
3. Select your repository
4. Railway auto-deploys!

### 3. Add Environment Variables
In Railway dashboard → Variables, add:
```
OPENAI_API_KEY=sk-your_openai_key_here
APP_HOST=0.0.0.0
APP_PORT=8000
```

### 4. Get Your URL
- Settings → Networking → Generate Domain
- You'll get: `your-app.up.railway.app`

### 5. Configure OMI
Open OMI mobile app → Developer Settings:
- **Webhook URL**: `https://your-app.up.railway.app/webhook`
- **Setup Completed URL**: `https://your-app.up.railway.app/setup-completed`
- **App Home URL**: `https://your-app.up.railway.app/`

### 6. Test It!
Say to your OMI: **"Rizz Meter"** or **"Lie Detector"**
Let person speak → Get dual analysis! ✅

---

## Local Testing (Before Deployment)

### 1. Install
```bash
cd rizz-meter-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Setup
Create `.env` file:
```env
OPENAI_API_KEY=sk-your_key_here
APP_HOST=0.0.0.0
APP_PORT=8000
```

### 3. Run
```bash
python main.py
```

### 4. Test
Open: `http://localhost:8000/test?dev=true`

---

## What You Need

- ✅ GitHub account (free)
- ✅ Railway account (free tier)
- ✅ OpenAI API key (get from platform.openai.com/api-keys)
- ✅ OMI device/app

---

## Files Structure (All in `rizz-meter-app/`)

```
rizz-meter-app/
├── main.py              # FastAPI app
├── rizz_detector.py     # Romantic interest detection
├── lie_detector.py      # Truthfulness detection
├── simple_storage.py    # Session management
├── requirements.txt     # Dependencies
├── railway.toml         # Railway config
└── Procfile            # Process config
```

---

## Environment Variables

**Required:**
- `OPENAI_API_KEY` - Get from platform.openai.com

**Optional (defaults work):**
- `APP_HOST=0.0.0.0`
- `APP_PORT=8000`

---

## OMI Configuration

| Field | URL |
|-------|-----|
| Webhook | `https://your-app.up.railway.app/webhook` |
| Setup Check | `https://your-app.up.railway.app/setup-completed` |
| Homepage | `https://your-app.up.railway.app/` |

---

## Trigger Phrases

Say any of these to your OMI:
- "Rizz Meter"
- "Check rizz"
- "Lie Detector"
- "Check if lying"
- "Are they telling the truth"

**Note:** "Rizz Meter" triggers BOTH analyses automatically!

---

## Response Format

You'll get:
```
💯🔥 Rizz Score: 85/100 (High)
✅ Truth Score: 90/100 (Very Low)

[Detailed analysis...]

Romantic Interest Signals:
• [signals detected]

Truthfulness Check:
• Truth Level: 90% (✅)
• [deception indicators]

✅ HIGH CONFIDENCE: Strong romantic interest AND statement appears genuine!
```

---

## Troubleshooting

### App won't start
- Check Railway logs
- Verify `OPENAI_API_KEY` is set
- Ensure port 8000 is available

### No responses from OMI
- Check webhook URL is correct
- Verify Railway app is running (check health endpoint)
- Check Railway logs for errors

### Analysis fails
- Verify OpenAI API key is valid
- Check you have OpenAI credits
- See Railway logs for specific errors

### Health check
Visit: `https://your-app.up.railway.app/health`
Should return: `{"status": "healthy", ...}`

---

## Quick Commands

```bash
# Test locally
python main.py

# Check health
curl https://your-app.up.railway.app/health

# View Railway logs
railway logs

# Restart Railway app
railway restart
```

---

## That's It!

**5 Steps:**
1. Push to GitHub ✅
2. Deploy on Railway ✅
3. Add OpenAI key ✅
4. Configure OMI URLs ✅
5. Say "Rizz Meter" ✅

**Done!** 🎉

---

**Need help?** Check `README.md` or `DEPLOYMENT_READY.md` for detailed instructions.

