# 🚀 Rizz Meter Quick Start Guide

## 5-Minute Setup

### 1. Install Dependencies (1 min)

```bash
cd rizz-meter-app
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get OpenAI API Key (1 min)

1. Go to https://platform.openai.com/api-keys
2. Create new secret key
3. Copy the key

### 3. Configure Environment (1 min)

Create `.env` file:

```bash
# Create .env file
touch .env  # or create manually
```

Add your OpenAI key:

```env
OPENAI_API_KEY=sk-your_openai_key_here
APP_HOST=0.0.0.0
APP_PORT=8000
```

### 4. Run the App (30 sec)

```bash
python main.py
```

You should see:
```
🔥 Rizz Meter app started!
==================================================
✅ Using file-based storage
🚀 Starting on 0.0.0.0:8000
==================================================
```

## Test It Out

### Option 1: Web Interface

1. Open http://localhost:8000/test?dev=true
2. Enter a voice transcript:
   ```
   Rizz Meter, Hey how are you doing today? I was just thinking about you and wanted to check in. You looked really good yesterday at the event by the way.
   ```
3. Click "Analyze Rizz"
4. See your rizz score! 🔥

### Option 2: With OMI Device

1. Deploy to Railway (see below)
2. In OMI app, configure:
   - Webhook: `https://your-app.up.railway.app/webhook`
   - Setup Check: `https://your-app.up.railway.app/setup-completed`
3. Say to your OMI: "Rizz Meter"
4. Let the person speak for a few seconds
5. Wait for notification with rizz score! 🎉

## Deploy to Production (Railway)

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Railway**:
   - Go to [railway.app](https://railway.app)
   - New Project → Deploy from GitHub
   - Select your repo
   - Add environment variables:
     ```
     OPENAI_API_KEY=sk-...
     APP_HOST=0.0.0.0
     APP_PORT=8000
     ```

3. **Get your URL**:
   - Settings → Networking → Generate Domain
   - You'll get: `your-app.up.railway.app`

4. **Configure OMI**:
   - Use your Railway URLs in OMI app settings

## Common Issues

### Port 8000 already in use
```bash
# Change port in .env
APP_PORT=8001

# Or kill existing process
lsof -ti:8000 | xargs kill -9
```

### OpenAI API key not working
- Make sure you have API credits
- Verify the key is correct (starts with `sk-`)
- Check OpenAI dashboard for usage

### No rizz score returned
- Check terminal logs for errors
- Verify OpenAI API key is set
- Ensure voice transcript has enough content (at least 20 characters)

## Next Steps

- Customize trigger phrases in `rizz_detector.py`
- Adjust segment collection (change `MIN_SEGMENTS` in `main.py`)
- Modify AI prompts in `rizz_detector.py` for different analysis styles

---

**Ready to go!** 🎉

Say "Rizz Meter" to your OMI and watch the magic happen! 🔥

