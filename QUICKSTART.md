# ⚡ Quick Start Guide

Get the MoM Generator running in 5 minutes!

## 🎯 Prerequisites

- Python 3.9+
- Node.js 18+
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

## 🚀 Quick Setup

### Windows Users

1. **Double-click `run.bat`** - That's it! The script will:
   - Check prerequisites
   - Set up virtual environment
   - Install dependencies
   - Start both servers
   - Open the app in your browser

2. **Add your OpenAI API Key** when prompted

### macOS/Linux Users

1. **Make script executable:**
```bash
chmod +x run.sh
```

2. **Run the script:**
```bash
./run.sh
```

3. **Add your OpenAI API Key** when prompted

## 🎮 Using the Application

1. **Load Sample Data**
   - Click "Load Sample" button
   - Review the pre-filled transcript

2. **Generate MoM**
   - Click "Generate Minutes of Meeting"
   - Wait 10-30 seconds for AI processing

3. **Review Results**
   - Check the generated MoM on the right
   - Review quality score and warnings
   - Download or copy the result

## 🔑 Getting OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys
4. Create new secret key
5. Copy and paste into `backend/.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

## 📍 Access Points

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## ❓ Troubleshooting

**Backend won't start?**
- Check if Python is installed: `python --version`
- Verify OpenAI API key in `backend/.env`

**Frontend won't start?**
- Check if Node.js is installed: `node --version`
- Try: `cd frontend && npm install`

**Can't generate MoM?**
- Verify backend is running on port 8000
- Check OpenAI API key is valid
- Ensure you have API credits

## 📚 Next Steps

- Read [README.md](README.md) for detailed documentation
- Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for manual setup
- Explore API at http://localhost:8000/docs

## 💡 Tips

- Use GPT-3.5 for faster/cheaper results (edit `backend/.env`)
- Include speaker names in transcripts for better results
- Fill in metadata fields for improved accuracy

---

**Need help?** Check the full documentation or open an issue.