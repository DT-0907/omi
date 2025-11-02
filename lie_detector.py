import re
from typing import Optional, Dict, List
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class LieDetector:
    """Detects deception signals from voice transcripts using advanced AI analysis."""
    
    TRIGGER_PHRASES = [
        # Lie detector variations
        "lie detector",
        "detect lie",
        "check if lying",
        "are they lying",
        "is this a lie",
        "truth detector",
        "verify truth",
        "check truth",
        "analyze truth",
        
        # Deception variations
        "detect deception",
        "check deception",
        "is this true",
        "are they telling the truth",
        "truth check",
        "verify statement",
        "analyze statement",
        
        # Voice analysis variations
        "analyze their voice",
        "check their truthfulness",
        "voice lie detector",
        "detect lies from voice",
        "voice truth analysis",
        
        # Casual variations
        "they lying",
        "is he lying",
        "is she lying",
        "are they honest",
        "trust check"
    ]
    
    @staticmethod
    def normalize_text(text: str) -> str:
        """Normalize text for comparison."""
        return text.lower().strip()
    
    @classmethod
    def detect_trigger(cls, text: str) -> bool:
        """Check if text contains a lie detector trigger phrase."""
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
    async def analyze_deception(cls, voice_transcript: str) -> Dict[str, any]:
        """
        Analyze voice transcript for deception signals.
        Returns dict with truth_score (0-100) and deception indicators.
        """
        try:
            response = await client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": """You are an expert forensic linguist analyzing statements for deception. Analyze the voice transcript for deception indicators.

Analyze these dimensions:

1. **Linguistic Markers**:
   - Uncertainty markers: "um", "uh", "like", "you know", "kind of"
   - Distancing language: avoiding direct statements
   - Qualifiers: "basically", "honestly", "to be honest", "truthfully"
   - Repetition: Repeating phrases unnecessarily

2. **Content Analysis**:
   - Lack of specific details when expected
   - Over-explanation (rehearsed story)
   - Contradictions within statement
   - Vague references
   - Logical inconsistencies

3. **Emotional Indicators**:
   - Stress markers: excessive filler words, pauses
   - Defensive language: "I'm not lying", "I swear"
   - Over-emphasis: excessive "really", "absolutely"
   - Lack of natural emotion when expected

Respond in this format:
TRUTH_SCORE: [number 0-100, where 100 = truthful, 0 = likely lying]
DECEPTION_LEVEL: [very low / low / medium / high / very high]
KEY_SIGNALS: [list 2-3 main deception indicators or "none detected"]

Examples:
Input: "I went to the store. Bought milk and bread. Came home."
Output:
TRUTH_SCORE: 90
DECEPTION_LEVEL: very low
KEY_SIGNALS: none detected

Input: "Um, well, I think I might have gone to the store. Maybe? Like, I'm being totally honest here, I really did."
Output:
TRUTH_SCORE: 35
DECEPTION_LEVEL: high
KEY_SIGNALS: Excessive uncertainty markers, over-emphasis, defensive language"""
                    },
                    {
                        "role": "user",
                        "content": f"Analyze this statement for deception:\n\n{voice_transcript}"
                    }
                ],
                temperature=0.3,
                max_tokens=150
            )
            
            result = response.choices[0].message.content.strip()
            
            # Parse response
            truth_score = 50
            deception_level = "unknown"
            key_signals = []
            
            for line in result.split('\n'):
                if line.startswith("TRUTH_SCORE:"):
                    try:
                        truth_score = int(line.replace("TRUTH_SCORE:", "").strip())
                    except:
                        pass
                elif line.startswith("DECEPTION_LEVEL:"):
                    deception_level = line.replace("DECEPTION_LEVEL:", "").strip().lower()
                elif line.startswith("KEY_SIGNALS:"):
                    signals_text = line.replace("KEY_SIGNALS:", "").strip()
                    if "none detected" not in signals_text.lower():
                        key_signals = [s.strip() for s in signals_text.split(',') if s.strip()]
            
            return {
                "truth_score": truth_score,
                "deception_score": 100 - truth_score,
                "deception_level": deception_level,
                "key_signals": key_signals
            }
            
        except Exception as e:
            print(f"⚠️  Lie detection failed: {e}", flush=True)
            return {
                "truth_score": 50,
                "deception_score": 50,
                "deception_level": "unknown",
                "key_signals": []
            }
    
    @classmethod
    async def check_if_complete(cls, accumulated_text: str, segment_count: int) -> Dict[str, bool]:
        """
        Check if we have enough voice content to analyze.
        Returns dict with is_complete boolean.
        """
        # Need at least 3 segments or substantial text
        min_text_length = 30
        
        if segment_count >= 5:
            return {"is_complete": True}
        
        if len(accumulated_text.strip()) >= min_text_length and segment_count >= 3:
            return {"is_complete": True}
        
        return {"is_complete": False}
