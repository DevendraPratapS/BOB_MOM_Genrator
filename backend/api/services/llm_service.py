from typing import Dict, Any, Optional
import json
import re
from pathlib import Path

class MoMGenerator:
    """Service for generating Minutes of Meeting using Claude (Anthropic) or Demo Mode"""
    
    def __init__(self, api_key: str, model: str = "claude-3-5-sonnet-20241022"):
        self.api_key = api_key
        self.model = model
        self.demo_mode = not api_key or api_key == "your_api_key_here_replace_this" or api_key == "demo"
        
        if not self.demo_mode:
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=api_key)
            except:
                self.demo_mode = True
        
        self.prompt_template = self._load_prompt()
    
    def _load_prompt(self) -> str:
        """Load the enhanced prompt from file"""
        prompt_path = Path(__file__).parent.parent.parent / "prompts" / "mom_prompt.txt"
        try:
            with open(prompt_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            # Fallback to basic prompt if file not found
            return "Generate comprehensive minutes of meeting from the following transcript:"
    
    def generate_mom(self, transcript: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Generate MoM from transcript
        
        Args:
            transcript: The meeting transcript text
            metadata: Optional metadata (title, date, attendees, etc.)
            
        Returns:
            Dictionary containing raw output, structured data, and usage info
        """
        
        # Construct full prompt
        full_prompt = self.prompt_template
        
        # Add metadata context if provided
        if metadata:
            context = "\n\n## MEETING CONTEXT:\n"
            if metadata.get('title'):
                context += f"- Meeting Title: {metadata['title']}\n"
            if metadata.get('date'):
                context += f"- Date: {metadata['date']}\n"
            if metadata.get('attendees'):
                context += f"- Attendees: {', '.join(metadata['attendees'])}\n"
            if metadata.get('duration'):
                context += f"- Duration: {metadata['duration']} minutes\n"
            
            full_prompt = context + "\n" + full_prompt
        
        # Add transcript
        full_prompt += f"\n\n## TRANSCRIPT:\n\n{transcript}"
        
        try:
            # Check if demo mode
            if self.demo_mode:
                return self._generate_demo_mom(transcript, metadata)
            
            # Call Claude API
            system_prompt = "You are an expert meeting analyst specializing in creating comprehensive, structured Minutes of Meeting. You are precise, thorough, and never hallucinate information."
            
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4000,
                temperature=0.3,
                system=system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": full_prompt
                    }
                ]
            )
            
            mom_text = response.content[0].text
            
            # Parse structured output
            parsed_mom = self._parse_mom(mom_text)
            
            return {
                "success": True,
                "raw_output": mom_text,
                "structured_data": parsed_mom,
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens,
                "model": self.model
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "raw_output": None,
                "structured_data": None
            }
    
    def _parse_mom(self, mom_text: str) -> Dict:
        """
        Parse markdown MoM into structured JSON
        
        Args:
            mom_text: The generated MoM in markdown format
            
        Returns:
            Structured dictionary with extracted sections
        """
        
        parsed = {
            "metadata": {},
            "executive_summary": {},
            "discussion_points": [],
            "decisions": [],
            "action_items": [],
            "risks": [],
            "parking_lot": [],
            "entities": {},
            "next_meeting": {}
        }
        
        try:
            # Extract metadata
            metadata_match = re.search(r'## 📋 METADATA\s*(.*?)(?=##|\Z)', mom_text, re.DOTALL)
            if metadata_match:
                metadata_text = metadata_match.group(1)
                parsed["metadata"] = self._extract_metadata(metadata_text)
            
            # Extract executive summary
            summary_match = re.search(r'## 📊 EXECUTIVE SUMMARY\s*(.*?)(?=##|\Z)', mom_text, re.DOTALL)
            if summary_match:
                summary_text = summary_match.group(1)
                parsed["executive_summary"] = self._extract_summary(summary_text)
            
            # Extract action items from table
            action_match = re.search(r'## 📝 ACTION ITEMS\s*(.*?)(?=##|\Z)', mom_text, re.DOTALL)
            if action_match:
                action_text = action_match.group(1)
                parsed["action_items"] = self._extract_table_data(action_text)
            
            # Extract decisions from table
            decision_match = re.search(r'## ✅ DECISIONS MADE\s*(.*?)(?=##|\Z)', mom_text, re.DOTALL)
            if decision_match:
                decision_text = decision_match.group(1)
                parsed["decisions"] = self._extract_table_data(decision_text)
            
            # Extract risks from table
            risk_match = re.search(r'## 🚨 RISKS & BLOCKERS\s*(.*?)(?=##|\Z)', mom_text, re.DOTALL)
            if risk_match:
                risk_text = risk_match.group(1)
                parsed["risks"] = self._extract_table_data(risk_text)
            
        except Exception as e:
            print(f"Error parsing MoM: {e}")
        
        return parsed
    
    def _extract_metadata(self, text: str) -> Dict:
        """Extract metadata fields"""
        metadata = {}
        patterns = {
            'title': r'\*\*Meeting Title:\*\*\s*(.+)',
            'date': r'\*\*Date:\*\*\s*(.+)',
            'time': r'\*\*Time:\*\*\s*(.+)',
            'duration': r'\*\*Duration:\*\*\s*(.+)',
            'meeting_type': r'\*\*Meeting Type:\*\*\s*(.+)',
            'attendees': r'\*\*Attendees:\*\*\s*(.+)',
        }
        
        for key, pattern in patterns.items():
            match = re.search(pattern, text)
            if match:
                metadata[key] = match.group(1).strip()
        
        return metadata
    
    def _extract_summary(self, text: str) -> Dict:
        """Extract executive summary fields"""
        summary = {}
        patterns = {
            'purpose': r'\*\*Purpose:\*\*\s*(.+)',
            'key_outcomes': r'\*\*Key Outcomes:\*\*\s*(.*?)(?=\*\*|$)',
            'critical_decisions': r'\*\*Critical Decisions:\*\*\s*(.+)',
            'action_items': r'\*\*Action Items:\*\*\s*(.+)',
            'next_steps': r'\*\*Next Steps:\*\*\s*(.+)',
        }
        
        for key, pattern in patterns.items():
            match = re.search(pattern, text, re.DOTALL)
            if match:
                summary[key] = match.group(1).strip()
        
        return summary
    
    def _extract_table_data(self, text: str) -> list:
        """Extract data from markdown tables"""
        items = []
        
        # Find table rows (skip header and separator)
        lines = text.strip().split('\n')
        for line in lines:
            if line.startswith('|') and not line.startswith('|---') and not line.startswith('| #'):
                # Parse table row
                cells = [cell.strip() for cell in line.split('|')[1:-1]]
                if len(cells) > 1 and cells[0].strip():  # Skip empty rows
                    items.append(cells)
        
        return items
    
    def _generate_demo_mom(self, transcript: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """Generate a demo MoM without AI"""
        
        title = metadata.get('title', 'Meeting') if metadata else 'Meeting'
        date = metadata.get('date', '2024-01-15') if metadata else '2024-01-15'
        attendees = metadata.get('attendees', ['John', 'Sarah', 'Mike']) if metadata else ['John', 'Sarah', 'Mike']
        
        demo_mom = f"""# Minutes of Meeting

## 📋 METADATA
- **Meeting Title:** {title}
- **Date:** {date}
- **Time:** 10:00 AM - 11:00 AM
- **Duration:** 60 minutes
- **Meeting Type:** Planning
- **Attendees:** {', '.join(attendees)}
- **Facilitator/Chair:** {attendees[0] if attendees else 'N/A'}

---

## 📊 EXECUTIVE SUMMARY

**Purpose:** This is a DEMO MODE meeting summary. No AI processing was performed.

**Key Outcomes:**
- Demo mode is active (no API key configured)
- This is sample output to demonstrate the UI
- To get real AI-generated MoMs, configure an API key

**Critical Decisions:** 0 (Demo Mode)

**Action Items:** 2 (Demo samples)

**Next Steps:** Configure API key to enable AI processing

---

## 🎯 DISCUSSION POINTS

### Demo Mode Active
- **Context:** The application is running in demo mode
- **Key Points Discussed:**
  - No API key has been configured
  - This is sample output for demonstration
  - The UI and structure are fully functional
- **Resolution/Outcome:** Configure Anthropic API key to enable real AI processing

---

## ✅ DECISIONS MADE

| # | Decision | Rationale | Decision Maker(s) | Impact Level | Date |
|---|----------|-----------|-------------------|--------------|------|
| 1 | Run in demo mode | No API key available | System | Low | {date} |

---

## 📝 ACTION ITEMS

| # | Action Item | Owner | Deadline | Priority | Dependencies | Status |
|---|-------------|-------|----------|----------|--------------|--------|
| 1 | Configure Anthropic API key | Admin | ASAP | High | None | Not Started |
| 2 | Test with real transcript | User | After API setup | Medium | Item 1 | Not Started |

---

## 🚨 RISKS & BLOCKERS

| Risk/Blocker | Impact | Mitigation Plan | Owner | Status |
|--------------|--------|-----------------|-------|--------|
| No API key configured | High | Obtain Anthropic API key | Admin | Open |

---

## 📎 REFERENCES & ATTACHMENTS

**Note:** This is demo output. Real MoM generation requires:
1. Anthropic API key from https://console.anthropic.com/
2. Or alternative AI service configuration
3. Or local LLM setup (Ollama)

---

**Generated in DEMO MODE** - Configure API key for real AI processing
"""
        
        parsed_mom = self._parse_mom(demo_mom)
        
        return {
            "success": True,
            "raw_output": demo_mom,
            "structured_data": parsed_mom,
            "tokens_used": 0,
            "model": "demo-mode"
        }

# Made with Bob
