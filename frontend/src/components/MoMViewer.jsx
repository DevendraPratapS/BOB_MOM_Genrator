import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import { Download, CheckCircle, AlertCircle, Copy, Check } from 'lucide-react'

function MoMViewer({ mom, validation }) {
  const [copied, setCopied] = useState(false)

  const handleCopy = () => {
    navigator.clipboard.writeText(mom)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const handleDownload = () => {
    const blob = new Blob([mom], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `MoM_${new Date().toISOString().split('T')[0]}.md`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  }

  const getQualityColor = (score) => {
    if (score >= 90) return 'success'
    if (score >= 75) return 'warning'
    return 'error'
  }

  return (
    <div className="mom-viewer">
      <div className="card">
        <div className="card-header">
          <h2>Generated Minutes of Meeting</h2>
          <div className="header-actions">
            <button 
              className="btn-secondary btn-sm"
              onClick={handleCopy}
              title="Copy to clipboard"
            >
              {copied ? <Check size={18} /> : <Copy size={18} />}
              {copied ? 'Copied!' : 'Copy'}
            </button>
            <button 
              className="btn-primary btn-sm"
              onClick={handleDownload}
              title="Download as Markdown"
            >
              <Download size={18} />
              Download
            </button>
          </div>
        </div>

        {validation && (
          <div className="validation-section">
            <div className={`quality-badge quality-${getQualityColor(validation.quality_score)}`}>
              <CheckCircle size={18} />
              Quality Score: {validation.quality_score}/100
            </div>
            
            {validation.recommendation && (
              <div className="recommendation">
                <strong>Recommendation:</strong> {validation.recommendation}
              </div>
            )}

            {validation.warnings && validation.warnings.length > 0 && (
              <div className="warnings">
                <h4>
                  <AlertCircle size={18} />
                  Warnings ({validation.warnings.length})
                </h4>
                <ul>
                  {validation.warnings.map((warning, idx) => (
                    <li key={idx}>{warning}</li>
                  ))}
                </ul>
              </div>
            )}

            {validation.issues && validation.issues.length > 0 && (
              <div className="issues">
                <h4>
                  <AlertCircle size={18} />
                  Issues ({validation.issues.length})
                </h4>
                <ul>
                  {validation.issues.map((issue, idx) => (
                    <li key={idx}>{issue}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}

        <div className="card-body">
          <div className="markdown-content">
            <ReactMarkdown>{mom}</ReactMarkdown>
          </div>
        </div>
      </div>
    </div>
  )
}

export default MoMViewer

// Made with Bob
