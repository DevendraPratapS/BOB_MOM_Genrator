# 🔄 Migration from OpenAI to Claude (Anthropic)

## ✅ Changes Made

The MoM Generator has been successfully migrated from OpenAI to **Claude (Anthropic)**.

### Files Modified

1. **`backend/api/services/llm_service.py`**
   - Replaced `openai` import with `anthropic`
   - Changed from `openai.OpenAI()` to `Anthropic()`
   - Updated API call from `chat.completions.create()` to `messages.create()`
   - Changed default model from `gpt-4-turbo` to `claude-3-5-sonnet-20241022`

2. **`backend/requirements.txt`**
   - Replaced `openai==1.3.5` with `anthropic==0.18.1`

3. **`backend/config.py`**
   - Changed `OPENAI_API_KEY` to `ANTHROPIC_API_KEY`
   - Changed `OPENAI_MODEL` to `ANTHROPIC_MODEL`

4. **`.env.example`**
   - Updated environment variable names
   - Changed default model reference

5. **`backend/api/routes/mom_generation.py`**
   - Updated to use `settings.ANTHROPIC_API_KEY`
   - Updated to use `settings.ANTHROPIC_MODEL`

## 🔑 Setup Instructions

### 1. Get Anthropic API Key

1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-ant-`)

### 2. Configure Environment

Create or update `backend/.env`:

```env
# Claude (Anthropic) Configuration
ANTHROPIC_API_KEY=sk-ant-your-actual-api-key-here
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022

# Database Configuration
DATABASE_URL=sqlite:///./mom.db

# Application Settings
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=True

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

This will install the `anthropic` package instead of `openai`.

### 4. Run the Application

```bash
# Backend
cd backend
python main.py

# Frontend (in new terminal)
cd frontend
npm run dev
```

## 📊 Claude Models Available

| Model | Description | Context Window | Best For |
|-------|-------------|----------------|----------|
| `claude-3-5-sonnet-20241022` | Latest, most capable | 200K tokens | Complex meetings, detailed analysis |
| `claude-3-opus-20240229` | Most intelligent | 200K tokens | Critical decisions, high accuracy |
| `claude-3-sonnet-20240229` | Balanced | 200K tokens | General use |
| `claude-3-haiku-20240307` | Fastest, cheapest | 200K tokens | Simple meetings, quick processing |

To change model, update `ANTHROPIC_MODEL` in `.env` file.

## 💰 Cost Comparison

### Claude Pricing (per 1M tokens)
- **Claude 3.5 Sonnet**: $3 input / $15 output
- **Claude 3 Opus**: $15 input / $75 output
- **Claude 3 Haiku**: $0.25 input / $1.25 output

### Estimated Cost per Meeting
- **Claude 3.5 Sonnet**: ~$0.02-0.05 per meeting
- **Claude 3 Haiku**: ~$0.001-0.003 per meeting (similar to GPT-3.5)

## 🔄 API Differences

### OpenAI (Previous)
```python
response = client.chat.completions.create(
    model="gpt-4-turbo",
    messages=[
        {"role": "system", "content": "..."},
        {"role": "user", "content": "..."}
    ]
)
text = response.choices[0].message.content
```

### Claude (Current)
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    system="...",  # System prompt separate
    messages=[
        {"role": "user", "content": "..."}
    ]
)
text = response.content[0].text
```

## ✨ Benefits of Claude

1. **Longer Context**: 200K tokens vs OpenAI's 128K
2. **Better Reasoning**: Excellent at structured output
3. **Cost Effective**: Competitive pricing
4. **No Organization Restrictions**: May be allowed where OpenAI isn't
5. **Strong Safety**: Built-in safety features

## 🧪 Testing

Test the migration:

```bash
cd backend
pytest tests/test_mom_generation.py
```

Or use the sample endpoint:
```bash
curl http://localhost:8000/api/sample
```

## 🔙 Reverting to OpenAI (if needed)

If you need to switch back:

1. Change `anthropic` to `openai` in `requirements.txt`
2. Update `llm_service.py` imports and API calls
3. Change config variables back to `OPENAI_*`
4. Update `.env` file

## 📝 Notes

- All functionality remains the same
- Same prompt template works with both
- Same output format and structure
- No frontend changes needed
- API endpoints unchanged

## ✅ Verification Checklist

- [ ] Anthropic API key obtained
- [ ] `.env` file updated with `ANTHROPIC_API_KEY`
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend starts without errors
- [ ] Can generate MoM from sample transcript
- [ ] Quality validation works
- [ ] Frontend connects successfully

---

**Migration Complete!** The application now uses Claude instead of OpenAI.