import { useState } from 'react'
import axios from 'axios'
import { Send, Loader2, FileUp, Sparkles } from 'lucide-react'

function MoMGenerator({ onMoMGenerated }) {
  const [transcript, setTranscript] = useState('')
  const [metadata, setMetadata] = useState({
    meeting_title: '',
    meeting_date: '',
    attendees: '',
    duration_minutes: '',
    meeting_type: 'Planning'
  })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const loadSampleTranscript = async () => {
    try {
      const response = await axios.get('/api/sample')
      setTranscript(response.data.transcript)
      setMetadata({
        meeting_title: response.data.metadata.title,
        meeting_date: response.data.metadata.date,
        attendees: response.data.metadata.attendees.join(', '),
        duration_minutes: response.data.metadata.duration_minutes,
        meeting_type: response.data.metadata.meeting_type
      })
    } catch (err) {
      setError('Failed to load sample transcript')
    }
  }

  const handleGenerate = async () => {
    if (!transcript.trim()) {
      setError('Please enter a transcript')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const response = await axios.post('/api/generate-mom', {
        transcript: transcript,
        meeting_title: metadata.meeting_title || null,
        meeting_date: metadata.meeting_date || null,
        attendees: metadata.attendees ? metadata.attendees.split(',').map(a => a.trim()) : null,
        duration_minutes: metadata.duration_minutes ? parseInt(metadata.duration_minutes) : null,
        meeting_type: metadata.meeting_type || null
      })

      if (response.data.success) {
        onMoMGenerated(response.data.mom, response.data.validation)
      } else {
        setError(response.data.error || 'Failed to generate MoM')
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate MoM. Please check your API connection.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="mom-generator">
      <div className="card">
        <div className="card-header">
          <h2>
            <FileUp size={24} />
            Input Meeting Transcript
          </h2>
          <button 
            className="btn-secondary btn-sm"
            onClick={loadSampleTranscript}
            disabled={loading}
          >
            Load Sample
          </button>
        </div>

        <div className="card-body">
          {/* Metadata Form */}
          <div className="metadata-form">
            <div className="form-row">
              <div className="form-group">
                <label>Meeting Title</label>
                <input
                  type="text"
                  placeholder="e.g., Sprint Planning Meeting"
                  value={metadata.meeting_title}
                  onChange={(e) => setMetadata({...metadata, meeting_title: e.target.value})}
                />
              </div>
              <div className="form-group">
                <label>Date</label>
                <input
                  type="date"
                  value={metadata.meeting_date}
                  onChange={(e) => setMetadata({...metadata, meeting_date: e.target.value})}
                />
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label>Attendees (comma-separated)</label>
                <input
                  type="text"
                  placeholder="e.g., John, Sarah, Mike"
                  value={metadata.attendees}
                  onChange={(e) => setMetadata({...metadata, attendees: e.target.value})}
                />
              </div>
              <div className="form-group">
                <label>Duration (minutes)</label>
                <input
                  type="number"
                  placeholder="e.g., 60"
                  value={metadata.duration_minutes}
                  onChange={(e) => setMetadata({...metadata, duration_minutes: e.target.value})}
                />
              </div>
            </div>

            <div className="form-group">
              <label>Meeting Type</label>
              <select
                value={metadata.meeting_type}
                onChange={(e) => setMetadata({...metadata, meeting_type: e.target.value})}
              >
                <option value="Planning">Planning</option>
                <option value="Review">Review</option>
                <option value="Strategy">Strategy</option>
                <option value="Standup">Standup</option>
                <option value="Decision">Decision</option>
                <option value="Other">Other</option>
              </select>
            </div>
          </div>

          {/* Transcript Input */}
          <div className="form-group">
            <label>Meeting Transcript *</label>
            <textarea
              value={transcript}
              onChange={(e) => setTranscript(e.target.value)}
              placeholder="Paste your meeting transcript here...&#10;&#10;Example:&#10;John: Let's start the meeting.&#10;Sarah: I have an update on the project.&#10;..."
              rows={12}
              disabled={loading}
            />
            <div className="char-count">
              {transcript.length} characters
            </div>
          </div>

          {error && (
            <div className="alert alert-error">
              {error}
            </div>
          )}

          <button
            className="btn-primary btn-lg"
            onClick={handleGenerate}
            disabled={loading || !transcript.trim()}
          >
            {loading ? (
              <>
                <Loader2 size={20} className="spinner" />
                Generating MoM...
              </>
            ) : (
              <>
                <Sparkles size={20} />
                Generate Minutes of Meeting
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  )
}

export default MoMGenerator

// Made with Bob
