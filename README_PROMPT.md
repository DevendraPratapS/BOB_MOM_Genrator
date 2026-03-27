# 📝 MoM Generator - AI Prompt Documentation

This document contains the enhanced AI prompt used to generate Minutes of Meeting (MoM) from meeting transcripts.

## 🎯 Overview

The MoM Generator uses a sophisticated, structured prompt that guides AI models (Claude, GPT-4, or local LLMs) to produce comprehensive, professional meeting minutes from raw transcripts.

## 📋 The Enhanced Prompt

The complete prompt is stored in `backend/prompts/mom_prompt.txt` and consists of several key sections:

### 1. **Role Definition**
```
You are an expert meeting analyst tasked with generating comprehensive, 
structured Minutes of Meeting (MoM) from meeting transcripts.
```

### 2. **Output Structure**

The prompt defines a comprehensive markdown structure with the following sections:

#### 📋 Metadata
- Meeting Title
- Date & Time
- Duration
- Meeting Type (Strategy/Planning/Review/Standup/Decision/Other)
- Attendees
- Facilitator/Chair
- Note Taker

#### 📊 Executive Summary
- Purpose (Why was the meeting held?)
- Key Outcomes (Main achievements)
- Critical Decisions (Count)
- Action Items (Count)
- Next Steps

#### 🎯 Discussion Points
For each topic:
- Context (Background/reason)
- Key Points Discussed
- Concerns Raised
- Resolution/Outcome

#### ✅ Decisions Made
Table format with:
- Decision statement
- Rationale
- Decision Maker(s)
- Impact Level (High/Medium/Low)
- Date

#### 📝 Action Items
Table format with:
- Action Item description
- Owner
- Deadline
- Priority (High/Medium/Low)
- Dependencies
- Status

#### 🚨 Risks & Blockers
- Risk/Blocker description
- Impact level
- Mitigation Plan
- Owner
- Status

#### 🅿️ Parking Lot
Items deferred for future discussion:
- Item
- Reason for Deferral
- Proposed Follow-up Date
- Owner

#### 📎 References & Attachments
- Documents Referenced
- Systems/Tools Mentioned
- External Links

#### 🏷️ Entities Extracted
- People Mentioned (with roles)
- Organizations
- Projects
- Technologies
- Dates & Deadlines

#### 📅 Next Meeting
- Date
- Time
- Agenda Items
- Preparation Required

### 3. **Quality Assurance Rules**

The prompt includes strict rules to ensure accuracy:

1. **Accuracy First**: Only include information explicitly stated
2. **No Hallucination**: Never invent details not in transcript
3. **Conflict Handling**: Document contradictory information
4. **Sensitive Information**: Mark with [CONFIDENTIAL] prefix
5. **Incomplete Information**: Use placeholders like [TBD], [Name not mentioned]
6. **Verbatim Quotes**: Use quotes for important statements
7. **Tone Indicators**: Note emotional context when relevant

### 4. **Special Handling Instructions**

#### For Noisy/Poor Quality Transcripts:
- Mark unclear sections: "[Audio unclear: approximate content]"
- Note uncertain speaker identification: "[Possibly Speaker A]"

#### For Unproductive Meetings:
- Still capture what was discussed
- Note: "Meeting did not reach concrete conclusions"

#### For Conflict/Disagreement:
- Document all perspectives fairly
- Note if consensus was not reached
- Capture agreed-upon next steps

#### For Technical Discussions:
- Preserve technical terminology
- Link to documentation when mentioned
- Capture technical decisions with full context

## 🔄 How It Works

### 1. **Input Processing**
```python
# The system combines the prompt with meeting context
full_prompt = prompt_template + meeting_context + transcript
```

### 2. **Context Addition**
```python
context = """
## MEETING CONTEXT:
- Meeting Title: Sprint Planning
- Date: 2024-01-15
- Attendees: John, Sarah, Mike
- Duration: 60 minutes
"""
```

### 3. **AI Processing**
The combined prompt is sent to the AI model (Claude/GPT-4/Local LLM) which:
- Analyzes the transcript
- Extracts structured information
- Generates formatted MoM
- Follows quality rules

### 4. **Output Validation**
The generated MoM is validated for:
- Completeness (all sections present)
- Quality score (0-100)
- Hallucination indicators
- Missing critical information

## 📊 Prompt Evolution

### Original Prompt Issues:
- ❌ Unstructured output
- ❌ Missing action items
- ❌ No quality validation
- ❌ Inconsistent format

### Enhanced Prompt Features:
- ✅ Comprehensive structure
- ✅ Quality assurance rules
- ✅ Special handling instructions
- ✅ Consistent markdown format
- ✅ Entity extraction
- ✅ Risk identification
- ✅ Parking lot for deferred items

## 🎨 Customization

You can customize the prompt by editing `backend/prompts/mom_prompt.txt`:

### Add Custom Sections:
```markdown
## 💰 BUDGET DISCUSSION
- Budget Allocated: [Amount]
- Expenses Discussed: [List]
- Approval Status: [Approved/Pending]
```

### Modify Output Format:
Change table structures, add/remove fields, adjust markdown formatting

### Add Industry-Specific Rules:
```markdown
### For Healthcare Meetings:
- Mark PHI with [PHI] prefix
- Include HIPAA compliance notes
- Document patient safety discussions
```

### Change Tone/Style:
Adjust the role definition and instructions for different tones (formal, casual, technical)

## 🔧 Technical Implementation

### Backend Integration:
```python
# backend/api/services/llm_service.py
class MoMGenerator:
    def _load_prompt(self) -> str:
        prompt_path = Path(__file__).parent.parent.parent / "prompts" / "mom_prompt.txt"
        with open(prompt_path, 'r', encoding='utf-8') as f:
            return f.read()
```

### AI Model Call:
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    system="You are an expert meeting analyst...",
    messages=[{"role": "user", "content": full_prompt}],
    temperature=0.3,  # Lower for consistency
    max_tokens=4000
)
```

## 📈 Performance Metrics

### Token Usage:
- **Prompt**: ~1,500 tokens
- **Transcript**: 500-2,000 tokens (varies)
- **Output**: 1,000-3,000 tokens
- **Total**: ~3,000-6,500 tokens per meeting

### Cost Estimates:
- **Claude 3.5 Sonnet**: $0.02-0.05 per meeting
- **GPT-4 Turbo**: $0.03-0.08 per meeting
- **Local LLM (Ollama)**: Free

### Quality Scores:
- **Excellent** (90-100): Ready for distribution
- **Good** (75-89): Minor review needed
- **Acceptable** (60-74): Review and edit
- **Poor** (<60): Regenerate recommended

## 🚀 Best Practices

### 1. **Transcript Quality**
- Include speaker names
- Use clear formatting
- Add timestamps if available
- Remove excessive filler words

### 2. **Metadata Provision**
- Always provide meeting title
- Include attendee list
- Specify meeting type
- Add date and duration

### 3. **Model Selection**
- **Claude 3.5 Sonnet**: Best for complex meetings
- **GPT-4 Turbo**: Good alternative
- **Claude 3 Haiku**: Fast, cheaper for simple meetings
- **Local LLM**: Privacy-focused, offline

### 4. **Post-Processing**
- Review generated MoM
- Verify action items
- Check dates and names
- Validate decisions

## 📚 References

- **Prompt Engineering Guide**: https://www.promptingguide.ai/
- **Claude Documentation**: https://docs.anthropic.com/
- **OpenAI Best Practices**: https://platform.openai.com/docs/guides/prompt-engineering

## 🔄 Version History

### v1.0 (Current)
- Enhanced structure with 10+ sections
- Quality assurance rules
- Special handling instructions
- Entity extraction
- Parking lot feature

### Future Enhancements:
- [ ] Multi-language support
- [ ] Industry-specific templates
- [ ] Sentiment analysis
- [ ] Auto-categorization
- [ ] Integration with calendar systems

---

**The prompt is the heart of the MoM Generator. Customize it to fit your organization's needs!**