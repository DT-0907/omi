from fastapi import FastAPI, Request, HTTPException, Query
from fastapi.responses import HTMLResponse, JSONResponse
import os
from dotenv import load_dotenv
from typing import List, Dict, Any
import asyncio

from simple_storage import SimpleSessionStorage
from rizz_detector import RizzDetector
from lie_detector import LieDetector

load_dotenv()

# Initialize services
rizz_detector = RizzDetector()
lie_detector = LieDetector()

app = FastAPI(
    title="Rizz Meter + Lie Detector OMI App",
    description="Detect romantic interest AND truthfulness from voice transcripts",
    version="2.0.0"
)

@app.on_event("startup")
async def startup_event():
    """App startup."""
    print("🔥 Rizz Meter app started!", flush=True)


@app.get("/")
async def root(uid: str = Query(None)):
    """Root endpoint - Homepage with instructions."""
    if not uid:
        return {
            "app": "Rizz Meter + Lie Detector OMI App",
            "version": "2.0.0",
            "status": "active",
            "features": [
                "Romantic interest detection (Rizz Score)",
                "Truthfulness detection (Truth Score)",
                "Dual analysis with warnings"
            ],
            "endpoints": {
                "webhook": "/webhook?uid=<user_id>",
                "setup_check": "/setup-completed?uid=<user_id>"
            }
        }
    
    return HTMLResponse(content=f"""
    <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Rizz Meter</title>
            <style>
                {get_mobile_css()}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="icon" style="font-size: 80px;">💯🔥</div>
                <h1>Rizz Meter</h1>
                <p style="font-size: 18px;">Detect if someone likes you from their voice</p>
                
                <div class="card" style="margin-top: 20px;">
                    <h3>✨ How It Works</h3>
                    <div class="steps">
                        <div class="step">
                            <div class="step-number">1</div>
                            <div class="step-content">
                                <strong>Say trigger phrase</strong> like "Rizz Meter" or "Check rizz"
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number">2</div>
                            <div class="step-content">
                                <strong>Let them speak</strong> - Collect 3-5 seconds of their voice
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number">3</div>
                            <div class="step-content">
                                <strong>AI Analysis</strong> - Analyzes for romantic interest AND truthfulness
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number">4</div>
                            <div class="step-content">
                                <strong>Dual Score</strong> - Get rizz score (0-100) + truth score (0-100) with detailed analysis
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="card">
                    <h3>🔍 Dual Analysis</h3>
                    <p style="text-align: left; margin-bottom: 16px;">
                        This app performs <strong>TWO analyses</strong> simultaneously:
                    </p>
                    <ul style="list-style: none; padding: 0; text-align: left;">
                        <li style="padding: 8px 0;">💯 <strong>Rizz Score</strong> - Romantic interest level (0-100)</li>
                        <li style="padding: 8px 0;">✅ <strong>Truth Score</strong> - Statement truthfulness (0-100)</li>
                    </ul>
                    <p style="text-align: left; margin-top: 16px; font-size: 14px; color: rgba(255,255,255,0.8);">
                        <strong>Why both?</strong> High rizz means nothing if they're lying! This gives you the complete picture. 🔥
                    </p>
                    </div>
                </div>
                
                <div class="card">
                    <h3>🎯 Trigger Phrases</h3>
                    <p style="text-align: left; margin-bottom: 12px; font-size: 14px;">
                        Say any of these phrases to activate analysis:
                    </p>
                    <div style="margin-bottom: 16px;">
                        <strong style="color: #f5576c;">💯 Rizz Meter:</strong>
                        <ul style="list-style: none; padding-left: 20px; margin-top: 8px;">
                            <li style="padding: 6px 0;">• "Rizz Meter"</li>
                            <li style="padding: 6px 0;">• "Check rizz"</li>
                            <li style="padding: 6px 0;">• "Do they like me"</li>
                            <li style="padding: 6px 0;">• "Analyze their interest"</li>
                        </ul>
                    </div>
                    <div>
                        <strong style="color: #f5576c;">✅ Lie Detector:</strong>
                        <ul style="list-style: none; padding-left: 20px; margin-top: 8px;">
                            <li style="padding: 6px 0;">• "Lie Detector"</li>
                            <li style="padding: 6px 0;">• "Check if lying"</li>
                            <li style="padding: 6px 0;">• "Are they telling the truth"</li>
                            <li style="padding: 6px 0;">• "Truth check"</li>
                        </ul>
                    </div>
                    <p style="text-align: left; margin-top: 16px; font-size: 13px; color: rgba(255,255,255,0.7);">
                        <strong>Note:</strong> When you say "Rizz Meter", the app automatically analyzes BOTH romantic interest AND truthfulness!
                    </p>
                </div>
                
                <div class="card">
                    <h3>💡 How to Use</h3>
                    <p style="text-align: left; margin-bottom: 16px;">
                        Simply say one of the trigger phrases to your OMI device when someone is talking, then let the person speak for a few seconds. The AI will analyze their voice for:
                    </p>
                    <ul style="list-style: none; padding: 0; text-align: left;">
                        <li style="padding: 8px 0;">✅ Language patterns (compliments, engagement)</li>
                        <li style="padding: 8px 0;">✅ Tone indicators (excited, nervous, flirtatious)</li>
                        <li style="padding: 8px 0;">✅ Content signals (personal topics, future plans)</li>
                        <li style="padding: 8px 0;">✅ Emotional engagement (interest in continuing conversation)</li>
                        <li style="padding: 8px 0;">✅ Romantic signals (flirtation, compliments, intimate topics)</li>
                    </ul>
                </div>
                
                <div class="card">
                    <h3>📊 Rizz Score Levels</h3>
                    <div class="steps">
                        <div class="step">
                            <div class="step-number" style="background: #f85149;">0-19</div>
                            <div class="step-content">
                                <strong>Very Low</strong> - No romantic interest detected
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number" style="background: #8b949e;">20-39</div>
                            <div class="step-content">
                                <strong>Low</strong> - Mostly friendly, not romantic
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number" style="background: #d29922;">40-69</div>
                            <div class="step-content">
                                <strong>Medium</strong> - Some interest, mixed signals
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number" style="background: #238636;">70-89</div>
                            <div class="step-content">
                                <strong>High</strong> - Strong romantic interest detected
                            </div>
                        </div>
                        <div class="step">
                            <div class="step-number" style="background: #238636;">90-100</div>
                            <div class="step-content">
                                <strong>Very High</strong> - Very strong attraction! 🔥
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="footer">
                    <p>Powered by <strong>Omi</strong> × <strong>AI</strong></p>
                    <p style="font-size: 13px; margin-top: 8px;">Voice-activated attraction & truthfulness detection</p>
                </div>
            </div>
        </body>
    </html>
    """)


@app.get("/setup-completed")
async def check_setup(uid: str = Query(..., description="User ID from OMI")):
    """Check if user has completed setup (always true for Rizz Meter - no setup needed)."""
    return {
        "is_setup_completed": True
    }


@app.post("/webhook")
async def webhook(
    request: Request,
    uid: str = Query(..., description="User ID from OMI"),
    session_id: str = Query(None, description="Session ID from OMI (optional)")
):
    """
    Real-time transcript webhook endpoint.
    Collects voice segments and analyzes for romantic interest.
    """
    # Use consistent session_id per user
    if not session_id:
        session_id = f"rizz_session_{uid}"
    
    # Parse payload from OMI
    try:
        payload = await request.json()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON payload: {str(e)}")
    
    # Handle both formats
    segments = []
    if isinstance(payload, dict):
        segments = payload.get("segments", [])
        if not session_id and "session_id" in payload:
            session_id = payload["session_id"]
    elif isinstance(payload, list):
        segments = payload
    
    # Log received data
    print(f"📥 Received {len(segments) if segments else 0} segment(s) from OMI", flush=True)
    if segments:
        for i, seg in enumerate(segments[:3]):
            text = seg.get('text', 'NO TEXT') if isinstance(seg, dict) else str(seg)
            print(f"   Segment {i}: {text[:100]}", flush=True)
    
    if not segments or not isinstance(segments, list):
        return {"status": "ok"}
    
    # Ensure consistent session_id
    if not session_id:
        session_id = f"rizz_session_{uid}"
    
    # Get or create session
    session = SimpleSessionStorage.get_or_create_session(session_id, uid)
    
    # Debug session state
    print(f"📊 Session state: mode={session.get('mode')}, count={session.get('segments_count', 0)}", flush=True)
    
    # Check if there's an idle recording session that should be processed
    if session.get("mode") == "recording":
        segments_count = session.get("segments_count", 0)
        accumulated = session.get("accumulated_text", "")
        idle_time = SimpleSessionStorage.get_session_idle_time(session_id)
        
        # If user has been silent for 5+ seconds and we have minimum segments, process now!
        if idle_time and idle_time > 5 and segments_count >= 3:
            print(f"⏱️  Timeout detected: {idle_time:.1f}s idle, {segments_count} segments", flush=True)
            SimpleSessionStorage.update_session(
                session_id,
                mode="analyzing"
            )
            # Process and return notification
            result_message = await process_rizz_analysis(session_id, accumulated, segments_count)
            if result_message and ("Rizz Score" in result_message or "❌" in result_message):
                print(f"✉️  TIMEOUT NOTIFICATION: {result_message}", flush=True)
                return {
                    "message": result_message,
                    "session_id": session_id,
                    "processed_segments": segments_count
                }
    
    # Process segments normally
    response_message = await process_segments(session, segments)
    
    # Only send notifications for final analysis (check for either Rizz Score or Truth Score)
    if response_message and ("Rizz Score" in response_message or "Truth Score" in response_message or "❌" in response_message):
        print(f"✉️  USER NOTIFICATION: {response_message}", flush=True)
        return {
            "message": response_message,
            "session_id": session_id,
            "processed_segments": len(segments)
        }
    
    # Silent response during collection
    print(f"🔇 Silent response: {response_message}", flush=True)
    return {"status": "ok"}


async def process_segments(
    session: dict,
    segments: List[Dict[str, Any]]
) -> str:
    """
    Collect voice segments after trigger, then AI analyzes for romantic interest AND/OR truthfulness.
    - Segment 1: Contains trigger phrase + start of voice
    - Segments 2-5: Continued voice content
    - AI analyzes all segments based on trigger type
    """
    # Extract text from segments
    segment_texts = [seg.get("text", "") for seg in segments]
    full_text = " ".join(segment_texts)
    
    session_id = session["session_id"]
    is_test_session = session_id.startswith("test_session")
    
    print(f"🔍 Received: '{full_text}'", flush=True)
    print(f"📊 Session mode: {session['mode']}, Count: {session.get('segments_count', 0)}/5", flush=True)
    
    # Check for trigger phrases (Rizz Meter OR Lie Detector)
    rizz_triggered = rizz_detector.detect_trigger(full_text) and session["mode"] == "idle"
    lie_triggered = lie_detector.detect_trigger(full_text) and session["mode"] == "idle"
    
    # Determine which analysis to run
    if rizz_triggered or lie_triggered:
        # Store analysis type in session (defaults to both for integrated experience)
        analysis_type = "both"  # Always run both analyses for best results
        # Extract content - prefer rizz detector extraction, fall back to lie detector
        voice_content = rizz_detector.extract_content(full_text) or lie_detector.extract_content(full_text)
        
        print(f"🎤 TRIGGER! Type: {analysis_type}, {'[TEST MODE] Processing immediately...' if is_test_session else 'Starting voice collection...'}", flush=True)
        print(f"   Content: '{voice_content or full_text}'", flush=True)
        
        # TEST MODE: Process entire text immediately
        if is_test_session and len(voice_content or full_text) > 10:
            print(f"🧪 Test mode: Processing full text as all segments...", flush=True)
            
            # Run both analyses in parallel
            rizz_result = await rizz_detector.analyze_rizz(voice_content or full_text)
            lie_result = await lie_detector.analyze_deception(voice_content or full_text)
            
            SimpleSessionStorage.reset_session(session_id)
            
            if rizz_result:
                rizz_score = rizz_result.get("rizz_score", 0)
                level = rizz_result.get("level", "unknown")
                analysis = rizz_result.get("analysis", "")
                signals = rizz_result.get("signals", [])
                rizz_emoji = rizz_result.get("emoji", "😐")
                
                truth_score = lie_result.get("truth_score", 50)
                deception_level = lie_result.get("deception_level", "unknown")
                lie_signals = lie_result.get("key_signals", [])
                
                if truth_score >= 80:
                    truth_emoji = "✅"
                elif truth_score >= 60:
                    truth_emoji = "🤔"
                elif truth_score >= 40:
                    truth_emoji = "⚠️"
                else:
                    truth_emoji = "🚩"
                
                signals_text = "\n• ".join(signals[:5]) if signals else "No clear signals detected"
                lie_signals_text = "\n• ".join(lie_signals[:3]) if lie_signals else "No deception indicators"
                
                message = f"""{rizz_emoji} Rizz Score: {rizz_score}/100 ({level.title()})
{truth_emoji} Truth Score: {truth_score}/100 ({deception_level.title()})

{analysis}

Romantic Interest Signals:
• {signals_text}

Truthfulness Check:
• Truth Level: {truth_score}% ({truth_emoji})
• {lie_signals_text if lie_signals else "Statement appears genuine"}"""
                
                if rizz_score >= 70 and truth_score < 50:
                    message += "\n\n⚠️ WARNING: High romantic interest detected, but statement shows deception indicators!"
                elif rizz_score >= 70 and truth_score >= 80:
                    message += "\n\n✅ HIGH CONFIDENCE: Strong romantic interest AND statement appears genuine!"
                
                print(f"🎉 SUCCESS! Rizz: {rizz_score}/100, Truth: {truth_score}/100", flush=True)
                return message
            else:
                return "❌ Analysis failed - please try again"
        
        # REAL MODE: Start collecting segments (for actual OMI device)
        SimpleSessionStorage.update_session(
            session_id,
            mode="recording",
            analysis_type=analysis_type,
            accumulated_text=voice_content or full_text,
            segments_count=1
        )
        
        print(f"📝 Analysis type: {analysis_type}", flush=True)
        return "collecting_1"
    
    # If in recording mode, collect more segments
    elif session["mode"] == "recording":
        accumulated = session.get("accumulated_text", "")
        segments_count = session.get("segments_count", 0)
        
        # Constants
        MIN_SEGMENTS = 3  # Minimum for quality
        GOOD_SEGMENTS = 5  # Ideal amount
        MAX_SEGMENTS = 7  # Safety limit
        IDLE_TIMEOUT = 5  # Process after 5s of silence
        
        # Check idle time to detect silence
        idle_time = SimpleSessionStorage.get_session_idle_time(session_id)
        
        # If user went silent for 5+ seconds, process what we have
        if idle_time and idle_time > IDLE_TIMEOUT and segments_count >= MIN_SEGMENTS:
            print(f"⏱️  User silent for {idle_time:.1f}s, processing with {segments_count} segments...", flush=True)
            should_process = True
        else:
            # Add this new segment
            accumulated += " " + full_text
            segments_count += 1
            
            print(f"📝 Segment {segments_count}: '{full_text}'", flush=True)
            print(f"📚 Full accumulated: '{accumulated[:150]}...'", flush=True)
            
            # Update session with new segment
            SimpleSessionStorage.update_session(
                session_id,
                accumulated_text=accumulated,
                segments_count=segments_count
            )
            
            # Collect at least 3 segments minimum
            if segments_count < MIN_SEGMENTS:
                print(f"⏳ Collecting minimum segments ({segments_count}/{MIN_SEGMENTS})...", flush=True)
                return f"collecting_{segments_count}"
            
            # Collect up to 5 segments for good quality
            if segments_count < GOOD_SEGMENTS:
                # Check if we have enough content
                check_result = await rizz_detector.check_if_complete(accumulated, segments_count)
                if check_result.get("is_complete"):
                    print(f"✅ Enough content, processing now...", flush=True)
                    should_process = True
                else:
                    print(f"⏳ Collecting segments ({segments_count}/{GOOD_SEGMENTS})...", flush=True)
                    return f"collecting_{segments_count}"
            else:
                should_process = False
            
            # Check if we hit max segments
            if segments_count >= MAX_SEGMENTS:
                print(f"⚠️  Reached max segments ({MAX_SEGMENTS}), processing now...", flush=True)
                should_process = True
            else:
                should_process = False
        
        # If not ready to process, return early
        if not should_process:
            return f"collecting_{segments_count}"
        
        # Mark as analyzing to prevent duplicates
        SimpleSessionStorage.update_session(
            session_id,
            mode="analyzing",
            accumulated_text=accumulated,
            segments_count=segments_count
        )
        
        # Process the analysis using helper function
        print(f"✅ Processing rizz analysis with {segments_count} segments...", flush=True)
        return await process_rizz_analysis(session_id, accumulated, segments_count)
    
    # If already analyzing, ignore additional segments
    elif session["mode"] == "analyzing":
        print(f"⏳ Already analyzing, ignoring this segment", flush=True)
        return "analyzing"
    
    # Passive listening
    return "listening"


async def process_rizz_analysis(session_id: str, accumulated: str, segments_count: int) -> str:
    """
    Process accumulated voice text and analyze for romantic interest AND truthfulness.
    Returns formatted message with rizz score and lie detection.
    """
    print(f"🧠 Analyzing {segments_count} segments for romantic interest and truthfulness...", flush=True)
    
    # Run both analyses in parallel
    rizz_result = await rizz_detector.analyze_rizz(accumulated)
    lie_result = await lie_detector.analyze_deception(accumulated)
    
    if not rizz_result:
        SimpleSessionStorage.reset_session(session_id)
        print(f"❌ Rizz analysis failed", flush=True)
        return "❌ Analysis failed - please try again"
    
    # Rizz analysis results
    rizz_score = rizz_result.get("rizz_score", 0)
    level = rizz_result.get("level", "unknown")
    analysis = rizz_result.get("analysis", "")
    signals = rizz_result.get("signals", [])
    rizz_emoji = rizz_result.get("emoji", "😐")
    
    # Lie detection results
    truth_score = lie_result.get("truth_score", 50)
    deception_score = lie_result.get("deception_score", 50)
    deception_level = lie_result.get("deception_level", "unknown")
    lie_signals = lie_result.get("key_signals", [])
    
    # Truthfulness emoji
    if truth_score >= 80:
        truth_emoji = "✅"
    elif truth_score >= 60:
        truth_emoji = "🤔"
    elif truth_score >= 40:
        truth_emoji = "⚠️"
    elif truth_score >= 20:
        truth_emoji = "🚩"
    else:
        truth_emoji = "❌"
    
    SimpleSessionStorage.reset_session(session_id)
    
    signals_text = "\n• ".join(signals[:5]) if signals else "No clear signals detected"
    lie_signals_text = "\n• ".join(lie_signals[:3]) if lie_signals else "No deception indicators"
    
    print(f"🎉 Analysis complete! Rizz: {rizz_score}/100, Truth: {truth_score}/100", flush=True)
    
    # Build comprehensive message
    message = f"""{rizz_emoji} Rizz Score: {rizz_score}/100 ({level.title()})
{truth_emoji} Truth Score: {truth_score}/100 ({deception_level.title()})

{analysis}

Romantic Interest Signals:
• {signals_text}

Truthfulness Check:
• Truth Level: {truth_score}% ({truth_emoji})
• {lie_signals_text if lie_signals else "Statement appears genuine"}"""
    
    # Add warning if high rizz but low truth
    if rizz_score >= 70 and truth_score < 50:
        message += "\n\n⚠️ WARNING: High romantic interest detected, but statement shows deception indicators!"
    elif rizz_score >= 70 and truth_score >= 80:
        message += "\n\n✅ HIGH CONFIDENCE: Strong romantic interest AND statement appears genuine!"
    
    return message


@app.get("/test")
async def test_interface(uid: str = Query("test_user_123"), dev: str = Query(None)):
    """Development testing interface."""
    if not dev or dev != "true":
        return HTMLResponse(content=f"""
        <html>
            <head>
                <meta name="viewport" content="width=device-width, initial-scale=1">
                <title>Not Found</title>
                <style>{get_mobile_css()}</style>
            </head>
            <body>
                <div class="container">
                    <div class="card" style="margin-top: 40px; padding: 40px 24px; text-align: center;">
                        <h1 style="font-size: 48px; margin-bottom: 16px;">404</h1>
                        <h2 style="border-bottom: none; padding-bottom: 0;">Page Not Found</h2>
                    </div>
                </div>
            </body>
        </html>
        """, status_code=404)
    
    return HTMLResponse(content=f"""
    <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Rizz Meter - Test Interface</title>
            <style>
                {get_mobile_css()}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header-success">
                    <h1>🧪 Test Interface</h1>
                    <p>Test Rizz Meter without OMI device</p>
                </div>

                <div class="card">
                    <h2>Test Voice Analysis</h2>
                    <div class="input-group">
                        <label>What would someone say to you:</label>
                        <textarea id="voiceInput" rows="5" placeholder='Example: "Hey how are you doing today? I was just thinking about you and wanted to check in. You looked really good yesterday at the event by the way."'></textarea>
                    </div>
                    <button class="btn btn-primary" onclick="sendCommand()">🔥 Analyze Rizz</button>
                    <button class="btn btn-secondary" onclick="clearLogs()">🗑️ Clear Logs</button>
                    
                    <div id="status" class="status"></div>
                </div>

                <div class="card">
                    <h3>Quick Examples (Click to use)</h3>
                    <div class="example" onclick="useExample(this)">
                        Rizz Meter, Hey how are you doing today? I was just thinking about you and wanted to check in. You looked really good yesterday at the event by the way.
                    </div>
                    <div class="example" onclick="useExample(this)">
                        Check rizz, Oh hey! I'm good, thanks for asking! Did you have fun at the party? I saw you there but didn't get a chance to say hi properly. We should hang out sometime.
                    </div>
                    <div class="example" onclick="useExample(this)">
                        Do they like me, Can you send me that file? Thanks.
                    </div>
                </div>

                <div class="card">
                    <h2>Activity Log</h2>
                    <div id="log" class="log">
                        <div class="log-entry">
                            <span class="timestamp">Ready</span>
                            <span>Waiting for commands...</span>
                        </div>
                    </div>
                </div>
            </div>

            <script>
                const sessionId = 'test_session_' + Date.now();
                
                function addLog(message) {{
                    const log = document.getElementById('log');
                    const entry = document.createElement('div');
                    entry.className = 'log-entry';
                    const time = new Date().toLocaleTimeString();
                    entry.innerHTML = `<span class="timestamp">[${{time}}]</span><span>${{message}}</span>`;
                    log.insertBefore(entry, log.firstChild);
                }}
                
                function setStatus(message, type = 'info') {{
                    const status = document.getElementById('status');
                    status.textContent = message;
                    status.className = 'status ' + type;
                    status.style.display = 'block';
                }}
                
                async function sendCommand() {{
                    const uid = 'test_user_123';
                    const voiceInput = document.getElementById('voiceInput').value;
                    
                    if (!voiceInput) {{
                        alert('Please enter voice transcript');
                        return;
                    }}
                    
                    setStatus('🔥 Analyzing rizz...', 'recording');
                    addLog('📤 Sending: "' + voiceInput.substring(0, 100) + '..."');
                    
                    try {{
                        const segments = [{{
                            text: voiceInput,
                            speaker: "SPEAKER_00",
                            speakerId: 0,
                            is_user: true,
                            start: 0.0,
                            end: 5.0
                        }}];
                        
                        const response = await fetch(`/webhook?session_id=${{sessionId}}&uid=${{uid}}`, {{
                            method: 'POST',
                            headers: {{ 'Content-Type': 'application/json' }},
                            body: JSON.stringify(segments)
                        }});
                        
                        const data = await response.json();
                        
                        if (response.ok) {{
                            if (data.message && data.message.includes('Rizz Score')) {{
                                setStatus(data.message, 'success');
                                addLog('✅ ' + data.message);
                            }} else if (data.message && data.message.includes('❌')) {{
                                setStatus(data.message, 'error');
                                addLog('❌ ' + data.message);
                            }} else {{
                                setStatus('Collecting voice...', 'recording');
                                addLog('📝 ' + (data.message || 'Processing...'));
                            }}
                        }} else {{
                            setStatus('❌ Error: ' + (data.message || 'Unknown error'), 'error');
                            addLog('❌ Error: ' + (data.message || 'Unknown error'));
                        }}
                    }} catch (error) {{
                        setStatus('❌ Network error', 'error');
                        addLog('❌ Network error: ' + error.message);
                    }}
                }}
                
                function useExample(element) {{
                    document.getElementById('voiceInput').value = element.textContent.trim();
                    addLog('📝 Example loaded');
                }}
                
                function clearLogs() {{
                    document.getElementById('log').innerHTML = '<div class="log-entry"><span class="timestamp">Cleared</span><span>Logs cleared</span></div>';
                    setStatus('');
                }}
            </script>
        </body>
    </html>
    """)


@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "service": "rizz-meter-lie-detector",
        "version": "2.0.0",
        "features": ["rizz_detection", "lie_detection"]
    }


def get_mobile_css() -> str:
    """Returns mobile-first CSS styles with romantic theme."""
    return """
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        @keyframes heartbeat {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #ffffff;
            min-height: 100vh;
            padding: 20px;
            line-height: 1.6;
            animation: fadeIn 0.5s ease-out;
        }
        
        .container {
            max-width: 650px;
            margin: 0 auto;
            animation: fadeIn 0.6s ease-out;
        }
        
        .icon {
            font-size: 64px;
            text-align: center;
            margin-bottom: 20px;
            animation: heartbeat 2s infinite;
            filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3));
        }
        
        h1 {
            color: #ffffff;
            font-size: 32px;
            font-weight: 600;
            text-align: center;
            margin-bottom: 12px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        
        h2 {
            color: #ffffff;
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 15px;
            border-bottom: 2px solid rgba(255,255,255,0.3);
            padding-bottom: 10px;
        }
        
        h3 {
            color: #ffffff;
            font-size: 19px;
            font-weight: 600;
            margin-bottom: 12px;
        }
        
        p {
            color: rgba(255,255,255,0.9);
            text-align: center;
            margin-bottom: 24px;
            font-size: 16px;
        }
        
        .header-success {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            padding: 40px 24px;
            border-radius: 12px;
            margin-bottom: 24px;
            border: 1px solid rgba(255,255,255,0.2);
        }
        
        .card {
            background: rgba(255,255,255,0.15);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            border: 1px solid rgba(255,255,255,0.2);
            transition: all 0.3s;
        }
        
        .card:hover {
            border-color: rgba(255,255,255,0.4);
            transform: translateY(-2px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        }
        
        .btn {
            display: inline-block;
            padding: 12px 24px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 500;
            font-size: 14px;
            border: none;
            cursor: pointer;
            transition: all 0.2s ease-in-out;
            margin: 8px 8px 8px 0;
            text-align: center;
            line-height: 20px;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: #ffffff;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.3);
        }
        
        .btn-secondary {
            background: rgba(255,255,255,0.2);
            color: #ffffff;
            border: 1px solid rgba(255,255,255,0.3);
        }
        
        .btn-secondary:hover {
            background: rgba(255,255,255,0.3);
        }
        
        .btn-block {
            display: block;
            width: 100%;
            text-align: center;
        }
        
        input[type="text"], textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid rgba(255,255,255,0.3);
            border-radius: 8px;
            font-size: 14px;
            font-family: inherit;
            background: rgba(255,255,255,0.1);
            color: #ffffff;
            transition: all 0.2s;
        }
        
        input[type="text"]:focus, textarea:focus {
            outline: none;
            border-color: rgba(255,255,255,0.5);
            background: rgba(255,255,255,0.15);
            box-shadow: 0 0 0 3px rgba(255,255,255,0.2);
        }
        
        textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        textarea::placeholder {
            color: rgba(255,255,255,0.6);
        }
        
        .input-group {
            margin-bottom: 15px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #ffffff;
            font-size: 14px;
        }
        
        .example {
            background: rgba(255,255,255,0.1);
            padding: 16px 18px;
            border-radius: 8px;
            margin: 12px 0;
            font-size: 14px;
            cursor: pointer;
            border: 1px solid rgba(255,255,255,0.2);
            color: rgba(255,255,255,0.9);
            transition: all 0.2s;
            line-height: 1.6;
        }
        
        .example:hover {
            border-color: rgba(255,255,255,0.4);
            background: rgba(255,255,255,0.15);
        }
        
        .steps {
            margin: 20px 0;
        }
        
        .step {
            display: flex;
            margin: 18px 0;
            align-items: flex-start;
            padding: 12px;
            border-radius: 8px;
            transition: background 0.2s;
        }
        
        .step:hover {
            background: rgba(255,255,255,0.1);
        }
        
        .step-number {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            margin-right: 14px;
            flex-shrink: 0;
            font-size: 14px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        
        .step-content {
            flex: 1;
            padding-top: 6px;
            font-size: 14px;
            line-height: 1.6;
            color: rgba(255,255,255,0.9);
        }
        
        .step-content strong {
            color: #ffffff;
        }
        
        ul, ol {
            margin-left: 20px;
        }
        
        li {
            margin: 8px 0;
            color: rgba(255,255,255,0.9);
        }
        
        strong {
            color: #ffffff;
            font-weight: 600;
        }
        
        .footer {
            text-align: center;
            color: rgba(255,255,255,0.8);
            margin-top: 40px;
            padding: 20px;
            font-size: 14px;
            border-top: 1px solid rgba(255,255,255,0.2);
        }
        
        .footer strong {
            color: #ffffff;
        }
        
        .status {
            padding: 15px;
            border-radius: 8px;
            margin: 15px 0;
            font-weight: 500;
            display: none;
            border: 1px solid;
            white-space: pre-line;
        }
        
        .status.info {
            background: rgba(88, 166, 255, 0.2);
            color: #ffffff;
            border-color: rgba(88, 166, 255, 0.4);
        }
        
        .status.recording {
            background: rgba(245, 87, 108, 0.2);
            color: #ffffff;
            border-color: rgba(245, 87, 108, 0.4);
        }
        
        .status.success {
            background: rgba(35, 134, 54, 0.2);
            color: #ffffff;
            border-color: rgba(35, 134, 54, 0.4);
        }
        
        .status.error {
            background: rgba(248, 81, 73, 0.2);
            color: #ffffff;
            border-color: rgba(248, 81, 73, 0.4);
        }
        
        .log {
            background: rgba(0,0,0,0.2);
            border: 1px solid rgba(255,255,255,0.2);
            border-radius: 8px;
            padding: 15px;
            max-height: 300px;
            overflow-y: auto;
            font-family: 'SFMono-Regular', 'Consolas', 'Liberation Mono', 'Menlo', monospace;
            font-size: 12px;
            margin-top: 15px;
        }
        
        .log-entry {
            padding: 5px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
            color: rgba(255,255,255,0.9);
        }
        
        .timestamp {
            color: rgba(255,255,255,0.6);
            margin-right: 10px;
        }
        
        @media (max-width: 480px) {
            body {
                padding: 12px;
            }
            
            .card {
                padding: 18px;
            }
            
            h1 {
                font-size: 26px;
            }
            
            .btn {
                display: block;
                width: 100%;
                margin: 10px 0;
            }
        }
    """


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("APP_PORT", 8000))
    host = os.getenv("APP_HOST", "0.0.0.0")
    
    print("🔥 Rizz Meter OMI App")
    print("=" * 50)
    print("✅ Using file-based storage")
    print(f"🚀 Starting on {host}:{port}")
    print("=" * 50)
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True
    )

