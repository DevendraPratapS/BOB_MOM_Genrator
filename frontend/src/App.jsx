import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import { FileText, Home } from 'lucide-react'

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-container">
            <Link to="/" className="nav-brand">
              <FileText size={24} />
              <span>MoM Generator</span>
            </Link>
            <div className="nav-links">
              <Link to="/" className="nav-link">
                <Home size={18} />
                <span>Home</span>
              </Link>
            </div>
          </div>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
          </Routes>
        </main>

        <footer className="footer">
          <p>&copy; 2024 MoM Generator. AI-Powered Meeting Minutes.</p>
        </footer>
      </div>
    </Router>
  )
}

export default App

// Made with Bob
