"""
Simple storage with file persistence - survives server restarts!
Stores session state for rizz meter analysis.
"""
from typing import Dict, Optional
from datetime import datetime
import json
import os

# Storage file paths - use /app/data for Railway persistence
STORAGE_DIR = os.getenv("STORAGE_DIR", os.path.dirname(os.path.abspath(__file__)))
# Check if we're on Railway (has /app/data volume)
if os.path.exists("/app/data"):
    STORAGE_DIR = "/app/data"
    print(f"📁 Using persistent storage at: /app/data", flush=True)
else:
    STORAGE_DIR = os.path.dirname(os.path.abspath(__file__))
    print(f"📁 Using local storage at: {STORAGE_DIR}", flush=True)

SESSIONS_FILE = os.path.join(STORAGE_DIR, "sessions_data.json")

# In-memory storage
sessions: Dict[str, dict] = {}

# Load from file on startup
def load_storage():
    global sessions
    try:
        if os.path.exists(SESSIONS_FILE):
            with open(SESSIONS_FILE, 'r') as f:
                sessions = json.load(f)
                print(f"✅ Loaded {len(sessions)} sessions from storage")
    except Exception as e:
        print(f"⚠️  Could not load sessions: {e}")

def save_sessions():
    try:
        with open(SESSIONS_FILE, 'w') as f:
            json.dump(sessions, f, default=str, indent=2)
    except Exception as e:
        print(f"⚠️  Could not save sessions: {e}")

# Load on module import
load_storage()


class SimpleSessionStorage:
    """Store session state in memory with file persistence."""
    
    @staticmethod
    def get_or_create_session(session_id: str, uid: str) -> dict:
        """Get or create a session."""
        if session_id not in sessions:
            sessions[session_id] = {
                "session_id": session_id,
                "uid": uid,
                "mode": "idle",  # idle, recording, analyzing, completed
                "analysis_type": "both",  # both, rizz, lie
                "segments_count": 0,
                "accumulated_text": "",
                "created_at": datetime.utcnow().isoformat()
            }
            print(f"🆕 Created new session: {session_id}", flush=True)
            save_sessions()
        return sessions[session_id]
    
    @staticmethod
    def update_session(session_id: str, **kwargs):
        """Update session fields."""
        if session_id in sessions:
            # Always update the last activity timestamp
            kwargs["last_segment_at"] = datetime.utcnow().isoformat()
            sessions[session_id].update(kwargs)
            save_sessions()
            print(f"💾 Updated session {session_id}: {kwargs}", flush=True)
        else:
            print(f"⚠️  Session {session_id} not found for update!", flush=True)
    
    @staticmethod
    def get_session_idle_time(session_id: str) -> Optional[float]:
        """Get seconds since last segment. Returns None if session doesn't exist."""
        if session_id not in sessions:
            return None
        
        last_segment = sessions[session_id].get("last_segment_at")
        if not last_segment:
            return None
        
        try:
            last_time = datetime.fromisoformat(last_segment)
            idle_seconds = (datetime.utcnow() - last_time).total_seconds()
            return idle_seconds
        except Exception:
            return None
    
    @staticmethod
    def reset_session(session_id: str):
        """Reset session to idle state."""
        if session_id in sessions:
            sessions[session_id].update({
                "mode": "idle",
                "segments_count": 0,
                "accumulated_text": ""
            })
            save_sessions()
            print(f"🔄 Reset session {session_id}", flush=True)

