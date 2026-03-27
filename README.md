# 🔄 MoM Generator - AI-Powered Minutes of Meeting

An intelligent web application that transforms meeting transcripts into comprehensive, structured Minutes of Meeting (MoM) using AI.

## ✨ Features

- **AI-Powered Analysis**: Leverages GPT-4 for intelligent extraction and structuring
- **Comprehensive Output**: Generates metadata, executive summary, decisions, action items, risks, and more
- **Quality Validation**: Built-in validation system with quality scoring
- **User-Friendly Interface**: Clean, modern React-based UI
- **Markdown Export**: Download generated MoM in markdown format
- **Sample Transcript**: Test with pre-loaded sample data

## 🏗️ Architecture

```
mom-generator/
├── backend/                 # FastAPI backend
│   ├── api/
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic (LLM, validation)
│   │   └── models/         # Database models
│   ├── prompts/            # Enhanced MoM generation prompt
│   └── config.py           # Configuration management
├── frontend/               # React frontend
│   └── src/
│       ├── components/     # React components
│       ├── pages/          # Page components
│       └── styles/         # CSS styles
├── database/               # Database schema
└── tests/                  # Test files
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+
- OpenAI API Key
- PostgreSQL (optional, SQLite works for development)

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp ../.env.example .env
# Edit .env and add your OPENAI_API_KEY
```

5. **Run the backend**
```bash
python main.py
```

Backend will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Run the development server**
```bash
npm run dev
```

Frontend will be available at `http://localhost:3000`

## 📖 Usage

### Using the Web Interface

1. Open `http://localhost:3000` in your browser
2. Click "Load Sample" to test with sample data, or enter your own:
   - Meeting metadata (title, date, attendees, etc.)
   - Meeting transcript
3. Click "Generate Minutes of Meeting"
4. Review the generated MoM with quality validation
5. Download or copy the result

### Using the API

**Generate MoM from transcript:**

```bash
curl -X POST "http://localhost:8000/api/generate-mom" \
  -H "Content-Type: application/json" \
  -d '{
    "transcript": "Your meeting transcript here...",
    "meeting_title": "Sprint Planning",
    "meeting_date": "2024-01-15",
    "attendees": ["John", "Sarah", "Mike"]
  }'
```

**Get sample transcript:**

```bash
curl "http://localhost:8000/api/sample"
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4-turbo

# Database Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/momdb

# Application Settings
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=True

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Database Setup (Optional)

For production use with PostgreSQL:

```bash
# Create database
createdb momdb

# Run schema
psql momdb < database/schema.sql
```

For development, SQLite is used by default (no setup required).

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/generate-mom` | POST | Generate MoM from transcript |
| `/api/upload-transcript` | POST | Upload transcript file |
| `/api/sample` | GET | Get sample transcript |
| `/api/health` | GET | Health check |
| `/api/models` | GET | List available LLM models |
| `/docs` | GET | Interactive API documentation |

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 📝 MoM Output Structure

The generated MoM includes:

1. **Metadata**: Title, date, attendees, duration, meeting type
2. **Executive Summary**: Purpose, key outcomes, decisions, next steps
3. **Discussion Points**: Detailed breakdown of topics discussed
4. **Decisions Made**: Table with decisions, rationale, decision makers, impact
5. **Action Items**: Table with tasks, owners, deadlines, priorities, dependencies
6. **Risks & Blockers**: Identified risks with mitigation plans
7. **Parking Lot**: Deferred items for future discussion
8. **References**: Documents, systems, and links mentioned
9. **Entities Extracted**: People, organizations, projects, technologies
10. **Next Meeting**: Scheduled follow-up details

## 🎯 Quality Validation

The system includes automatic quality validation:

- **Quality Score**: 0-100 based on completeness and accuracy
- **Warnings**: Potential issues (missing owners, uncertain information)
- **Issues**: Critical problems that need attention
- **Recommendations**: Actionable suggestions for improvement

## 💰 Cost Estimation

- **GPT-4 Turbo**: ~$0.01-0.03 per meeting (1000-3000 tokens)
- **GPT-3.5 Turbo**: ~$0.001-0.003 per meeting (cheaper alternative)

## 🔒 Security Considerations

- Store API keys in environment variables, never in code
- Use HTTPS in production
- Implement authentication for production deployments
- Sanitize user inputs
- Review generated content before sharing sensitive information

## 🚢 Deployment

### Docker Deployment (Recommended)

```bash
# Build and run with Docker Compose
docker-compose up -d
```

### Manual Deployment

1. Set up production environment variables
2. Use a production WSGI server (e.g., Gunicorn)
3. Set up reverse proxy (e.g., Nginx)
4. Configure SSL certificates
5. Set up database backups

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🆘 Troubleshooting

### Common Issues

**Backend won't start:**
- Check if port 8000 is available
- Verify OpenAI API key is set correctly
- Ensure all dependencies are installed

**Frontend won't connect to backend:**
- Verify backend is running on port 8000
- Check CORS settings in backend config
- Clear browser cache

**Low quality scores:**
- Ensure transcript is clear and complete
- Include speaker names in transcript
- Provide metadata for better context

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check the documentation at `/docs`
- Review the sample transcript for format guidance

## 🎓 Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

---

**Built with ❤️ using FastAPI, React, and OpenAI GPT-4**