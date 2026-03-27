from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent.parent))

from api.services.llm_service import MoMGenerator
from api.services.validation_service import MoMValidator
from config import settings

router = APIRouter(prefix="/api", tags=["MoM Generation"])

class TranscriptInput(BaseModel):
    """Input model for transcript"""
    transcript: str
    meeting_title: Optional[str] = None
    meeting_date: Optional[str] = None
    attendees: Optional[List[str]] = None
    duration_minutes: Optional[int] = None
    meeting_type: Optional[str] = None

class MoMResponse(BaseModel):
    """Response model for generated MoM"""
    success: bool
    mom_id: Optional[str] = None
    mom: Optional[str] = None
    structured_data: Optional[dict] = None
    validation: Optional[dict] = None
    tokens_used: Optional[int] = None
    error: Optional[str] = None

@router.post("/generate-mom", response_model=MoMResponse)
async def generate_mom(input_data: TranscriptInput):
    """
    Generate Minutes of Meeting from transcript
    
    Args:
        input_data: Transcript and optional metadata
        
    Returns:
        Generated MoM with validation results
    """
    try:
        # Initialize services
        generator = MoMGenerator(
            api_key=settings.ANTHROPIC_API_KEY,
            model=settings.ANTHROPIC_MODEL
        )
        validator = MoMValidator()
        
        # Prepare metadata
        metadata = {
            "title": input_data.meeting_title,
            "date": input_data.meeting_date,
            "attendees": input_data.attendees,
            "duration": input_data.duration_minutes,
            "meeting_type": input_data.meeting_type
        }
        
        # Generate MoM
        result = generator.generate_mom(
            transcript=input_data.transcript,
            metadata=metadata
        )
        
        if not result["success"]:
            raise HTTPException(status_code=500, detail=result["error"])
        
        # Validate generated MoM
        validation_result = validator.validate(result["structured_data"])
        
        # TODO: Save to database when DB is set up
        # mom_id = await save_mom_to_db(result, validation_result)
        
        return MoMResponse(
            success=True,
            mom_id="temp-id-" + str(datetime.now().timestamp()),
            mom=result["raw_output"],
            structured_data=result["structured_data"],
            validation=validation_result,
            tokens_used=result.get("tokens_used")
        )
    
    except Exception as e:
        return MoMResponse(
            success=False,
            error=str(e)
        )

@router.post("/upload-transcript")
async def upload_transcript(file: UploadFile = File(...)):
    """
    Upload transcript file (txt, pdf, docx)
    
    Args:
        file: Uploaded file
        
    Returns:
        Extracted text content
    """
    try:
        # Check file extension
        allowed_extensions = ['.txt', '.pdf', '.docx']
        file_extension = Path(file.filename).suffix.lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400, 
                detail=f"File type not supported. Allowed: {', '.join(allowed_extensions)}"
            )
        
        # Read file content
        content = await file.read()
        
        # Extract text based on file type
        if file_extension == '.txt':
            text = content.decode('utf-8')
        elif file_extension == '.pdf':
            # TODO: Implement PDF text extraction
            text = "PDF extraction not implemented yet"
        elif file_extension == '.docx':
            # TODO: Implement DOCX text extraction
            text = "DOCX extraction not implemented yet"
        
        return {
            "success": True,
            "filename": file.filename,
            "text": text,
            "length": len(text)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@router.get("/models")
async def get_available_models():
    """Get list of available LLM models"""
    return {
        "models": [
            {
                "id": "gpt-4-turbo",
                "name": "GPT-4 Turbo",
                "description": "Most capable model, best for complex meetings",
                "cost_per_token": 0.00001
            },
            {
                "id": "gpt-3.5-turbo",
                "name": "GPT-3.5 Turbo",
                "description": "Faster and cheaper, good for simple meetings",
                "cost_per_token": 0.000001
            }
        ]
    }

# Sample transcript for testing
SAMPLE_TRANSCRIPT = """
John: Good morning everyone. Let's start our sprint planning meeting.
Sarah: Hi John. I've prepared the backlog items for review.
Mike: Great, I'm ready to discuss the technical requirements.
John: Perfect. Sarah, can you walk us through the priority items?
Sarah: Sure. Our top priority is the API redesign project. We need to modernize our REST endpoints.
Mike: I agree. The current API has performance issues. I estimate this will take 3 weeks.
John: That sounds reasonable. Sarah, can you be the project lead on this?
Sarah: Absolutely. I'll have a detailed plan ready by Friday.
John: Excellent. Mike, can you support Sarah with the technical architecture?
Mike: Yes, I'll work on the database optimization part.
John: Great. Let's also discuss the mobile app updates.
Sarah: The mobile team requested new authentication features.
Mike: I can help with the backend integration for that.
John: Perfect. Let's target completion by end of month. Any blockers?
Sarah: We might need additional server resources for testing.
John: I'll talk to IT about that. Anything else?
Mike: No, I think we're good.
John: Alright, let's wrap up. Thanks everyone.
"""

@router.get("/sample")
async def get_sample_transcript():
    """Get sample transcript for testing"""
    return {
        "transcript": SAMPLE_TRANSCRIPT,
        "metadata": {
            "title": "Sprint Planning Meeting",
            "date": "2024-01-15",
            "attendees": ["John", "Sarah", "Mike"],
            "duration_minutes": 30,
            "meeting_type": "Planning"
        }
    }

# Made with Bob
