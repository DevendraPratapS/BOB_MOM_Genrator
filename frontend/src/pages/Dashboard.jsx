import { useState } from 'react'
import MoMGenerator from '../components/MoMGenerator'
import MoMViewer from '../components/MoMViewer'
import { Sparkles, FileText, Clock } from 'lucide-react'

function Dashboard() {
  const [generatedMoM, setGeneratedMoM] = useState(null)
  const [validation, setValidation] = useState(null)

  const handleMoMGenerated = (mom, validationResult) => {
    setGeneratedMoM(mom)
    setValidation(validationResult)
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>
          <Sparkles size={32} />
          AI-Powered Minutes of Meeting Generator
        </h1>
        <p className="subtitle">
          Transform your meeting transcripts into comprehensive, structured minutes instantly
        </p>
      </div>

      <div className="features-grid">
        <div className="feature-card">
          <FileText size={24} />
          <h3>Structured Output</h3>
          <p>Get organized MoM with decisions, action items, and risks</p>
        </div>
        <div className="feature-card">
          <Sparkles size={24} />
          <h3>AI-Powered</h3>
          <p>Leverages GPT-4 for intelligent analysis and extraction</p>
        </div>
        <div className="feature-card">
          <Clock size={24} />
          <h3>Save Time</h3>
          <p>Generate comprehensive minutes in seconds, not hours</p>
        </div>
      </div>

      <div className="content-grid">
        <div className="generator-section">
          <MoMGenerator onMoMGenerated={handleMoMGenerated} />
        </div>

        {generatedMoM && (
          <div className="viewer-section">
            <MoMViewer mom={generatedMoM} validation={validation} />
          </div>
        )}
      </div>
    </div>
  )
}

export default Dashboard

// Made with Bob
