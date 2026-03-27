# 🚀 Complete Setup Guide - MoM Generator

This guide will walk you through setting up the MoM Generator application from scratch.

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] Python 3.9 or higher installed
- [ ] Node.js 18 or higher installed
- [ ] OpenAI API account and API key
- [ ] Git installed (optional, for cloning)
- [ ] Code editor (VS Code recommended)
- [ ] Terminal/Command Prompt access

## 🔧 Step-by-Step Setup

### Step 1: Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. **Save this key securely** - you'll need it later

### Step 2: Project Setup

#### Option A: Clone Repository (if available)
```bash
git clone <repository-url>
cd MOM
```

#### Option B: Use Existing Project
```bash
cd c:/Workspace/MOM
```

### Step 3: Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create Python virtual environment:**

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- OpenAI (AI integration)
- SQLAlchemy (database)
- Uvicorn (server)
- And other dependencies

4. **Create environment file:**

Create a `.env` file in the backend directory:

```bash
# Windows
copy ..\.env.example .env

# macOS/Linux
cp ../.env.example .env
```

5. **Edit `.env` file:**

Open `.env` in your editor and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_MODEL=gpt-4-turbo

DATABASE_URL=sqlite:///./mom.db
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=True

CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

6. **Test backend:**
```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

7. **Verify backend is working:**

Open browser and go to:
- `http://localhost:8000` - Should show welcome message
- `http://localhost:8000/docs` - Should show API documentation

**Keep this terminal running!**

### Step 4: Frontend Setup

Open a **NEW terminal window** (keep backend running in the first one).

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install Node.js dependencies:**
```bash
npm install
```

This will install:
- React (UI framework)
- Vite (build tool)
- Axios (HTTP client)
- React Router (navigation)
- And other dependencies

3. **Start development server:**
```bash
npm run dev
```

You should see:
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

4. **Open application:**

Open browser and go to `http://localhost:3000`

You should see the MoM Generator interface!

### Step 5: Test the Application

1. **Click "Load Sample" button** to load sample transcript
2. **Click "Generate Minutes of Meeting"**
3. Wait for AI to process (10-30 seconds)
4. Review the generated MoM on the right side
5. Try downloading or copying the result

## 🎯 Verification Checklist

Verify everything is working:

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Can access `http://localhost:8000/docs`
- [ ] Can access `http://localhost:3000`
- [ ] Sample transcript loads successfully
- [ ] MoM generation works
- [ ] Can download generated MoM

## 🐛 Troubleshooting

### Backend Issues

**Problem: "Module not found" error**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Problem: "Port 8000 already in use"**
```bash
# Solution: Change port in .env file
APP_PORT=8001
```

**Problem: "OpenAI API error"**
- Check your API key is correct in `.env`
- Verify you have credits in your OpenAI account
- Check internet connection

### Frontend Issues

**Problem: "Cannot connect to backend"**
- Verify backend is running on port 8000
- Check browser console for CORS errors
- Clear browser cache and reload

**Problem: "npm install fails"**
```bash
# Solution: Clear npm cache and retry
npm cache clean --force
npm install
```

**Problem: Port 3000 already in use**
- Vite will automatically use next available port (5173)
- Or stop other applications using port 3000

### Common Issues

**Problem: "CORS error in browser console"**
- Verify CORS_ORIGINS in backend `.env` includes your frontend URL
- Restart backend after changing `.env`

**Problem: "Slow MoM generation"**
- Normal for first request (cold start)
- GPT-4 takes 10-30 seconds
- Consider using GPT-3.5 for faster results (change OPENAI_MODEL in .env)

## 📊 Database Setup (Optional)

For production or if you want to persist data:

### PostgreSQL Setup

1. **Install PostgreSQL:**
   - Windows: Download from [postgresql.org](https://www.postgresql.org/download/)
   - macOS: `brew install postgresql`
   - Linux: `sudo apt-get install postgresql`

2. **Create database:**
```bash
createdb momdb
```

3. **Run schema:**
```bash
psql momdb < database/schema.sql
```

4. **Update `.env`:**
```env
DATABASE_URL=postgresql://username:password@localhost:5432/momdb
```

### SQLite (Default)

SQLite is used by default - no setup required!
Database file will be created automatically at `backend/mom.db`

## 🔐 Security Best Practices

1. **Never commit `.env` file to Git**
   - Already in `.gitignore`
   - Keep API keys secret

2. **Use environment-specific configs**
   - Development: `.env`
   - Production: Use secure secret management

3. **Rotate API keys regularly**
   - Generate new OpenAI API keys periodically
   - Revoke old keys

## 🚀 Next Steps

Now that setup is complete:

1. **Explore the API documentation:**
   - Visit `http://localhost:8000/docs`
   - Try different endpoints

2. **Customize the prompt:**
   - Edit `backend/prompts/mom_prompt.txt`
   - Restart backend to apply changes

3. **Test with your own transcripts:**
   - Paste real meeting transcripts
   - Adjust metadata fields

4. **Review generated MoMs:**
   - Check quality scores
   - Review warnings and suggestions

## 📚 Additional Resources

- **FastAPI Tutorial:** https://fastapi.tiangolo.com/tutorial/
- **React Documentation:** https://react.dev/learn
- **OpenAI API Guide:** https://platform.openai.com/docs/guides/gpt
- **Vite Guide:** https://vitejs.dev/guide/

## 💡 Tips for Best Results

1. **Transcript Quality:**
   - Include speaker names
   - Use clear formatting
   - Include timestamps if available

2. **Metadata:**
   - Fill in all metadata fields
   - Accurate attendee list improves extraction
   - Specify meeting type for better context

3. **Model Selection:**
   - GPT-4 Turbo: Best quality, slower, more expensive
   - GPT-3.5 Turbo: Faster, cheaper, good for simple meetings

4. **Cost Management:**
   - Monitor token usage in responses
   - Use shorter transcripts for testing
   - Consider GPT-3.5 for development

## 🆘 Getting Help

If you encounter issues:

1. Check this guide's troubleshooting section
2. Review error messages carefully
3. Check browser console (F12) for frontend errors
4. Check terminal output for backend errors
5. Verify all prerequisites are installed
6. Ensure API key is valid and has credits

## ✅ Setup Complete!

You're now ready to use the MoM Generator!

Try generating your first Minutes of Meeting and explore the features.

---

**Happy Meeting Documenting! 📝**