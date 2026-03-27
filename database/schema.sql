-- MoM Generator Database Schema
-- PostgreSQL

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Meetings table
CREATE TABLE IF NOT EXISTS meetings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(255) NOT NULL,
    meeting_date TIMESTAMP,
    duration_minutes INTEGER,
    attendees JSONB,
    meeting_type VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Minutes of Meeting table
CREATE TABLE IF NOT EXISTS minutes_of_meeting (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    meeting_id UUID REFERENCES meetings(id) ON DELETE CASCADE,
    raw_transcript TEXT,
    generated_mom TEXT NOT NULL,
    structured_data JSONB,
    version INTEGER DEFAULT 1,
    tokens_used INTEGER,
    model_used VARCHAR(50),
    quality_score INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(100)
);

-- Action Items table
CREATE TABLE IF NOT EXISTS action_items (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    meeting_id UUID REFERENCES meetings(id) ON DELETE CASCADE,
    mom_id UUID REFERENCES minutes_of_meeting(id) ON DELETE CASCADE,
    description TEXT NOT NULL,
    owner VARCHAR(100),
    deadline TIMESTAMP,
    priority VARCHAR(20),
    status VARCHAR(50) DEFAULT 'Not Started',
    dependencies TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Decisions table
CREATE TABLE IF NOT EXISTS decisions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    meeting_id UUID REFERENCES meetings(id) ON DELETE CASCADE,
    mom_id UUID REFERENCES minutes_of_meeting(id) ON DELETE CASCADE,
    decision TEXT NOT NULL,
    rationale TEXT,
    decision_maker VARCHAR(100),
    impact VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_meetings_date ON meetings(meeting_date);
CREATE INDEX IF NOT EXISTS idx_meetings_type ON meetings(meeting_type);
CREATE INDEX IF NOT EXISTS idx_mom_meeting_id ON minutes_of_meeting(meeting_id);
CREATE INDEX IF NOT EXISTS idx_action_items_meeting_id ON action_items(meeting_id);
CREATE INDEX IF NOT EXISTS idx_action_items_owner ON action_items(owner);
CREATE INDEX IF NOT EXISTS idx_action_items_status ON action_items(status);
CREATE INDEX IF NOT EXISTS idx_decisions_meeting_id ON decisions(meeting_id);

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for updated_at
CREATE TRIGGER update_meetings_updated_at BEFORE UPDATE ON meetings
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_action_items_updated_at BEFORE UPDATE ON action_items
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Sample data for testing (optional)
-- INSERT INTO meetings (title, meeting_date, duration_minutes, attendees, meeting_type)
-- VALUES 
--     ('Sprint Planning', '2024-01-15 10:00:00', 60, '["John", "Sarah", "Mike"]'::jsonb, 'Planning'),
--     ('Quarterly Review', '2024-01-20 14:00:00', 90, '["Alice", "Bob", "Charlie"]'::jsonb, 'Review');

-- Made with Bob
