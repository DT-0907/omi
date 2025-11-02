# 💯🔥 Rizz Meter + Lie Detector OMI App

Voice-activated romantic interest AND truthfulness detection through your OMI device. Simply say "Rizz Meter" followed by the person's voice, and AI will analyze if they like you AND if they're being truthful!

## ✨ Features

- **🎤 Voice-Activated** - Say "Rizz Meter" or "Lie Detector" and let them speak
- **🧠 AI-Powered** - Analyzes voice transcripts for romantic interest AND truthfulness
- **📊 Dual Analysis** - Get BOTH Rizz Score (0-100) AND Truth Score (0-100)
- **🔍 Signal Detection** - Identifies specific romantic interest signals
- **✅ Truth Detection** - Detects deception indicators and truthfulness
- **⚡ Real-Time** - Fast analysis in seconds
- **📱 Mobile-First UI** - Beautiful responsive design
- **🔕 Silent Collection** - Only notifies when analysis is complete
- **⚠️ Smart Warnings** - Alerts when high rizz but low truth detected

## 🚀 Quick Start

### For OMI Users

1. **Install the app** in your OMI mobile app (configure webhook URLs)
2. **Start using it!**
   - Say: "Rizz Meter" or "Check rizz"
   - Let the person speak for 3-5 seconds
   - Get instant rizz score with detailed analysis! ✅

### Trigger Phrases

**Rizz Meter:**
- "Rizz Meter"
- "Check rizz"
- "Do they like me"
- "Check my rizz"
- "Analyze their interest"
- "Detect attraction"

**Lie Detector:**
- "Lie Detector"
- "Check if lying"
- "Are they telling the truth"
- "Truth check"
- "Detect deception"
- "Verify truth"

**Note:** When you say "Rizz Meter", the app automatically analyzes BOTH romantic interest AND truthfulness!

### How It Works

**The app intelligently collects and analyzes voice:**
1. Detects trigger phrase (Rizz Meter OR Lie Detector) → Starts collecting voice
2. Automatically collects 3-5 segments (voice content)
3. Sends all segments to AI for DUAL analysis
4. AI analyzes for TWO things simultaneously:
   
   **Romantic Interest (Rizz Score):**
   - Language patterns (compliments, engagement)
   - Tone indicators (excited, nervous, flirtatious)
   - Content signals (personal topics, future plans)
   - Emotional engagement (interest in continuing conversation)
   - Romantic signals (flirtation, compliments, intimate topics)
   
   **Truthfulness (Truth Score):**
   - Linguistic markers (uncertainty, distancing language)
   - Content analysis (contradictions, inconsistencies)
   - Emotional indicators (stress, defensive language)
   - Statement structure (logical inconsistencies)
5. Returns BOTH scores (0-100 each) with detailed analysis
6. Provides warnings if high rizz but low truth
7. Notifies you with complete results! 🎉

**Example:**
```
You: "Rizz Meter"
     [collecting voice silently...]
Person: "Hey how are you doing today? I was just thinking about you..."
     [collecting voice silently...]
Person: "...and wanted to check in. You looked really good yesterday..."
     [AI analyzing...]
     
Result: 
💯🔥 Rizz Score: 85/100 (High)
✅ Truth Score: 90/100 (Very Low)

Strong romantic interest detected through personal thoughts, physical 
compliment, and making time to reach out.

Romantic Interest Signals:
• Mentions thinking about them
• Gives physical compliment
• Initiates contact to check in
• Uses "by the way" to casually slip in compliment

Truthfulness Check:
• Truth Level: 90% (✅)
• No deception indicators

✅ HIGH CONFIDENCE: Strong romantic interest AND statement appears genuine!
```

## 🎯 OMI App Configuration

| Field | Value |
|-------|-------|
| **Webhook URL** | `https://your-app.up.railway.app/webhook` |
| **App Home URL** | `https://your-app.up.railway.app/` |
| **Setup Completed URL** | `https://your-app.up.railway.app/setup-completed` |

## 🛠️ Development Setup

### Prerequisites

- Python 3.10+
- OpenAI API key
- OMI device and app

### Installation

```bash
# Clone or navigate to the repository
cd rizz-meter-app

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your OpenAI API key
```

### Configuration

Create `.env` file with:

```env
# OpenAI API Key (required)
OPENAI_API_KEY=sk-your_openai_key_here

# App Settings
APP_HOST=0.0.0.0
APP_PORT=8000
```

### Run Locally

```bash
source venv/bin/activate
python main.py
```

Visit `http://localhost:8000/test?dev=true` to test!

## ☁️ Railway Deployment

### Quick Deploy

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Railway**
   - Go to [railway.app](https://railway.app)
   - New Project → Deploy from GitHub
   - Select your repo
   - Add environment variables (from your `.env`)

3. **Get your URL**
   - Settings → Networking → Generate Domain
   - You'll get: `your-app.up.railway.app`

4. **Configure OMI**
   - Use your Railway URLs in OMI app settings

### Railway Environment Variables

Add these in Railway dashboard:

```
OPENAI_API_KEY=sk-...
APP_HOST=0.0.0.0
APP_PORT=8000
```

## 🧪 Testing

### Web Interface

Visit `https://your-app.up.railway.app/test?dev=true` to:
- Test voice analysis by typing transcripts
- See real-time logs
- Verify rizz scores are being calculated

### With OMI Device

1. Configure webhook URLs in OMI Developer Settings
2. Enable the integration
3. Say: "Rizz Meter" followed by trigger
4. Let person speak for a few seconds
5. Wait for AI processing (silent)
6. Get notification with rizz score! 🎉

## 📊 Rizz Score Levels

| Score | Level | Meaning |
|-------|-------|---------|
| 0-19 | Very Low | No romantic interest detected |
| 20-39 | Low | Mostly friendly, not romantic |
| 40-69 | Medium | Some interest, mixed signals |
| 70-89 | High | Strong romantic interest detected |
| 90-100 | Very High | Very strong attraction! 🔥 |

## 🧠 AI Processing

The app uses OpenAI GPT-4o for intelligent analysis:

1. **Collection** - Gathers 3-5 segments (~3-5 seconds) of voice content
2. **Analysis** - Analyzes for romantic interest signals:
   - Language patterns (compliments, engagement, enthusiasm)
   - Tone indicators (excited, nervous, flirtatious, casual, disinterested)
   - Content signals (personal topics, future plans together, physical proximity)
   - Emotional engagement (interest in continuing conversation)
   - Romantic signals (flirtation, compliments, intimate topics)
3. **Scoring** - Calculates rizz score (0-100) based on detected signals
4. **Feedback** - Returns detailed analysis with specific signals found

**Example Analysis:**

```
Input: "Hey how are you doing today? I was just thinking about you and wanted 
to check in. You looked really good yesterday at the event by the way."

AI Output:
RIZZ_SCORE: 85
LEVEL: high
ANALYSIS: Strong romantic interest shown through personal thoughts, physical 
compliment, and making time to reach out. Clear signs of attraction.
SIGNALS: Mentions thinking about them, gives physical compliment, initiates 
contact to check in, uses "by the way" to casually slip in compliment
```

## 🔐 Privacy & Ethics

**Important Notes:**
- This app analyzes voice transcripts for entertainment/educational purposes
- Results are AI-generated estimates, not definitive truth
- Respect others' privacy and consent when using this app
- Results should not be the sole basis for important decisions
- Use responsibly and ethically

## 🐛 Troubleshooting

### "Analysis failed"
- Check Railway logs for errors
- Verify OpenAI API key is set correctly
- Ensure you have OpenAI API credits

### "No voice content detected"
- Make sure trigger phrase is spoken clearly
- Ensure person speaks for at least 3-5 seconds
- Check that segments are being received (see logs)

### "Railway deployment fails"
- Verify all environment variables are set
- Check build logs for specific errors
- Ensure Python version is 3.10+

## 📁 Project Structure

```
rizz-meter-app/
├── main.py                  # FastAPI application with mobile-first UI
├── rizz_detector.py         # AI-powered romantic interest analysis
├── lie_detector.py          # AI-powered truthfulness/deception analysis
├── simple_storage.py        # File-based storage (sessions)
├── requirements.txt         # Python dependencies
├── railway.toml            # Railway deployment config
├── Procfile                # Process configuration
├── .env.example             # Environment template
├── README.md                # This file
├── QUICKSTART.md           # Quick setup guide
├── DEPLOYMENT_READY.md     # Deployment checklist
├── OMI_INTEGRATION_CHECK.md # Integration verification
└── .gitignore              # Git ignore rules
```

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Homepage with instructions (mobile-first) |
| `/webhook` | POST | Real-time transcript processor |
| `/setup-completed` | GET | Check if user setup is complete (always true) |
| `/test` | GET | Web testing interface |
| `/health` | GET | Health check |

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🆘 Support

- **OMI Docs**: [docs.omi.me](https://docs.omi.me)
- **OpenAI API**: [platform.openai.com](https://platform.openai.com)

## 🎉 Credits

Built for the [OMI](https://omi.me) ecosystem.

- **OMI Team** - Amazing wearable AI platform
- **OpenAI** - Intelligent text analysis

---

**Made with ❤️ for voice-first attraction detection**

**Features:**
- 🎤 Voice-activated rizz detection
- 🧠 AI-powered romantic interest analysis
- 📊 Detailed rizz score (0-100)
- 📱 Mobile-first beautiful UI
- ⚡ Real-time processing

