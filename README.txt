# AI Blog Idea Generator (.env Setup)

## 1) Install dependencies
```bash
pip install streamlit openai python-dotenv
```

## 2) Create your `.env`
- Duplicate `.env.example` and rename to `.env`
- Put your real key:
```
OPENAI_API_KEY=sk-your-new-key-here
```

## 3) Run
```bash
streamlit run app.py
```

## Notes
- `.gitignore` already ignores `.env`
- Never commit your real key
