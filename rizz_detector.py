import re
from typing import Optional, Dict
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class RizzDetector:
    """Detects romantic interest signals from voice transcripts."""
    
    TRIGGER_PHRASES = [
        # Rizz Meter variations
        "rizz meter",
        "check rizz",
        "check my rizz",
        "measure rizz",
        "rizz check",
        "my rizz",
        
        # Interest detection variations
        "do they like me",
        "does he like me",
        "does she like me",
        "are they interested",
        "check if they like me",
        "analyze their interest",
        "detect interest",
        "romantic interest",
        
        # Voice analysis variations
        "analyze their voice",
        "check their tone",
        "voice analysis",
        "detect attraction",
        "signs of interest",
        
        # Casual variations
        "are they into me",
        "do they like me",
        "they like me",
        "crush detector",
        "attraction meter"
    ]
    
    @staticmethod
    def normalize_text(text: str) -> str:
        """Normalize text for comparison."""
        return text.lower().strip()
    
    @classmethod
    def detect_trigger(cls, text: str) -> bool:
        """Check if text contains a rizz meter trigger phrase."""
        normalized = cls.normalize_text(text)
        return any(trigger in normalized for trigger in cls.TRIGGER_PHRASES)
    
    @classmethod
    def extract_content(cls, text: str) -> Optional[str]:
        """Extract voice content after trigger phrase."""
        normalized = cls.normalize_text(text)
        
        # Find the trigger phrase
        trigger_index = -1
        matched_trigger = None
        for trigger in cls.TRIGGER_PHRASES:
            idx = normalized.find(trigger)
            if idx != -1:
                trigger_index = idx
                matched_trigger = trigger
                break
        
        if trigger_index == -1:
            return None
        
        # Extract content after trigger
        start_index = trigger_index + len(matched_trigger)
        content = text[start_index:].strip()
        
        return content if content else None
    
    @classmethod
    async def analyze_rizz(cls, voice_transcript: str) -> Dict[str, any]:
        """
        Analyze voice transcript for romantic interest signals.
        Returns dict with rizz_score (0-100), level, analysis, and signals.
        """
        try:
            response = await client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": """You are an expert at analyzing romantic interest and attraction from voice transcripts and speech patterns. Analyze the given voice transcript and determine if the person speaking shows romantic interest or attraction.

You will analyze:
1. **Language patterns**: Compliments, personal questions, engagement, enthusiasm
2. **Tone indicators**: Excited, nervous, flirtatious, casual, disinterested
3. **Content signals**: Personal topics, future plans together, physical proximity mentions, playful teasing
4. **Emotional engagement**: Shows interest in continuing conversation, asks follow-up questions, shares personal info
5. **Romantic signals**: Flirtation, compliments, intimate topics, making time for the person

IMPORTANT RULES:
- BE REALISTIC: Not everyone who is friendly is romantically interested
- Look for SPECIFIC signals, not just general friendliness
- High rizz (70-100): Clear romantic interest, flirtation, personal compliments, future plans
- Medium rizz (40-69): Some interest, friendly but possibly more, mixed signals
- Low rizz (20-39): Friendly but platonic, casual conversation
- Very low rizz (0-19): Disinterested, purely transactional, or clearly not interested

Respond in this EXACT format:

RIZZ_SCORE: [number 0-100]
LEVEL: [very low / low / medium / high / very high]
ANALYSIS: [2-3 sentence explanation of why this score]
SIGNALS: [list 3-5 specific signals found, or "no clear romantic signals"]

Examples:

Input: "Hey how are you doing today? I was just thinking about you and wanted to check in. You looked really good yesterday at the event by the way."
Output:
RIZZ_SCORE: 75
LEVEL: high
ANALYSIS: Strong romantic interest shown through personal thoughts, physical compliment, and making time to reach out. Clear signs of attraction.
SIGNALS: Mentions thinking about them, gives physical compliment, initiates contact to check in, uses "by the way" to casually slip in compliment

Input: "Can you send me that file? Thanks."
Output:
RIZZ_SCORE: 5
LEVEL: very low
ANALYSIS: Purely transactional communication with no personal engagement or romantic signals.
SIGNALS: Transactional request only, no personal engagement, no compliments, purely functional

Input: "Oh hey! I'm good, thanks for asking! Did you have fun at the party? I saw you there but didn't get a chance to say hi properly."
Output:
RIZZ_SCORE: 55
LEVEL: medium
ANALYSIS: Shows some interest with engaged response and mention of noticing them, but still fairly casual. Could be friendly or potentially more.
SIGNALS: Engaged response, asks follow-up question, mentions noticing them, shows interest in their experience"""
                    },
                    {
                        "role": "user",
                        "content": f"Voice transcript to analyze:\n\n{voice_transcript}\n\nAnalyze for romantic interest:"
                    }
                ],
                temperature=0.4,
                max_tokens=200
            )
            
            result = response.choices[0].message.content.strip()
            
            # Parse response
            rizz_score = 0
            level = "unknown"
            analysis = ""
            signals = []
            
            lines = result.split('\n')
            for line in lines:
                if line.startswith("RIZZ_SCORE:"):
                    try:
                        score_text = line.replace("RIZZ_SCORE:", "").strip()
                        rizz_score = int(score_text)
                    except:
                        rizz_score = 50  # Default if parsing fails
                elif line.startswith("LEVEL:"):
                    level = line.replace("LEVEL:", "").strip().lower()
                elif line.startswith("ANALYSIS:"):
                    analysis = line.replace("ANALYSIS:", "").strip()
                elif line.startswith("SIGNALS:"):
                    signals_text = line.replace("SIGNALS:", "").strip()
                    signals = [s.strip() for s in signals_text.split(',') if s.strip()]
            
            # Generate emoji based on score
            if rizz_score >= 80:
                emoji = "💯🔥"
            elif rizz_score >= 60:
                emoji = "🔥"
            elif rizz_score >= 40:
                emoji = "😊"
            elif rizz_score >= 20:
                emoji = "🤷"
            else:
                emoji = "😬"
            
            # Generate friendly message
            if rizz_score >= 70:
                message = f"High rizz! {emoji} Strong romantic interest detected!"
            elif rizz_score >= 50:
                message = f"Medium rizz {emoji} Some interest, but mixed signals"
            elif rizz_score >= 30:
                message = f"Low rizz {emoji} Mostly friendly, not romantic"
            else:
                message = f"Very low rizz {emoji} No romantic interest detected"
            
            return {
                "rizz_score": rizz_score,
                "level": level,
                "analysis": analysis,
                "signals": signals,
                "emoji": emoji,
                "message": message
            }
            
        except Exception as e:
            print(f"⚠️  Rizz analysis failed: {e}", flush=True)
            # Fallback response
            return {
                "rizz_score": 50,
                "level": "unknown",
                "analysis": "Could not analyze the voice transcript. Please try again.",
                "signals": [],
                "emoji": "❓",
                "message": "Analysis failed - please try again"
            }
    
    @classmethod
    async def check_if_complete(cls, accumulated_text: str, segment_count: int) -> Dict[str, bool]:
        """
        Check if we have enough voice content to analyze.
        Returns dict with is_complete boolean.
        """
        # Need at least 3 segments or substantial text
        min_text_length = 20
        
        if segment_count >= 5:
            return {"is_complete": True}
        
        if len(accumulated_text.strip()) >= min_text_length and segment_count >= 3:
            return {"is_complete": True}
        
        return {"is_complete": False}

