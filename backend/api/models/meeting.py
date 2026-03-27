from sqlalchemy import Column, String, Integer, DateTime, JSON, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()

def generate_uuid():
    return str(uuid.uuid4())

class Meeting(Base):
    """Meeting model"""
    __tablename__ = "meetings"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    title = Column(String(255), nullable=False)
    meeting_date = Column(DateTime, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    attendees = Column(JSON, nullable=True)  # List of attendee names
    meeting_type = Column(String(50), nullable=True)  # Strategy/Planning/Review/etc
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    mom = relationship("MinutesOfMeeting", back_populates="meeting", uselist=False)
    action_items = relationship("ActionItem", back_populates="meeting")
    decisions = relationship("Decision", back_populates="meeting")
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "meeting_date": self.meeting_date.isoformat() if self.meeting_date else None,
            "duration_minutes": self.duration_minutes,
            "attendees": self.attendees,
            "meeting_type": self.meeting_type,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class MinutesOfMeeting(Base):
    """Minutes of Meeting model"""
    __tablename__ = "minutes_of_meeting"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    meeting_id = Column(String, ForeignKey("meetings.id"), nullable=False)
    raw_transcript = Column(Text, nullable=True)
    generated_mom = Column(Text, nullable=False)
    structured_data = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    tokens_used = Column(Integer, nullable=True)
    model_used = Column(String(50), nullable=True)
    quality_score = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String(100), nullable=True)
    
    # Relationships
    meeting = relationship("Meeting", back_populates="mom")
    
    def to_dict(self):
        return {
            "id": self.id,
            "meeting_id": self.meeting_id,
            "generated_mom": self.generated_mom,
            "structured_data": self.structured_data,
            "version": self.version,
            "tokens_used": self.tokens_used,
            "model_used": self.model_used,
            "quality_score": self.quality_score,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class ActionItem(Base):
    """Action Item model"""
    __tablename__ = "action_items"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    meeting_id = Column(String, ForeignKey("meetings.id"), nullable=False)
    mom_id = Column(String, ForeignKey("minutes_of_meeting.id"), nullable=True)
    description = Column(Text, nullable=False)
    owner = Column(String(100), nullable=True)
    deadline = Column(DateTime, nullable=True)
    priority = Column(String(20), nullable=True)  # High/Medium/Low
    status = Column(String(50), default="Not Started")  # Not Started/In Progress/Completed/Blocked
    dependencies = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    meeting = relationship("Meeting", back_populates="action_items")
    
    def to_dict(self):
        return {
            "id": self.id,
            "meeting_id": self.meeting_id,
            "description": self.description,
            "owner": self.owner,
            "deadline": self.deadline.isoformat() if self.deadline else None,
            "priority": self.priority,
            "status": self.status,
            "dependencies": self.dependencies,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class Decision(Base):
    """Decision model"""
    __tablename__ = "decisions"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    meeting_id = Column(String, ForeignKey("meetings.id"), nullable=False)
    mom_id = Column(String, ForeignKey("minutes_of_meeting.id"), nullable=True)
    decision = Column(Text, nullable=False)
    rationale = Column(Text, nullable=True)
    decision_maker = Column(String(100), nullable=True)
    impact = Column(String(20), nullable=True)  # High/Medium/Low
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    meeting = relationship("Meeting", back_populates="decisions")
    
    def to_dict(self):
        return {
            "id": self.id,
            "meeting_id": self.meeting_id,
            "decision": self.decision,
            "rationale": self.rationale,
            "decision_maker": self.decision_maker,
            "impact": self.impact,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

# Made with Bob
