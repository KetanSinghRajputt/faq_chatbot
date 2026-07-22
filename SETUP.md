# Installation and Setup Guide

## Complete Project Checklist

Your FAQ Chatbot project is complete with the following components:

### ✅ Core Modules
- [x] `faq_data.py` - FAQ database with 10 sample Q&As
- [x] `preprocessor.py` - NLP preprocessing (NLTK-based)
- [x] `matcher.py` - Question matching engine (TF-IDF + cosine similarity)
- [x] `chatbot.py` - Main chatbot orchestration
- [x] `app.py` - Flask web server

### ✅ User Interfaces
- [x] `templates/index.html` - Beautiful web UI
- [x] `static/style.css` - Responsive styling

### ✅ Examples & Documentation
- [x] `test_chatbot.py` - Comprehensive test suite
- [x] `examples.py` - Integration examples
- [x] `README.md` - Full documentation
- [x] `QUICKSTART.md` - Quick start guide

### ✅ Configuration
- [x] `requirements.txt` - All dependencies

---

## Installation Steps

### Step 1: Install Python Dependencies
```bash
cd c:\Users\kr420\Desktop\chatbot
pip install -r requirements.txt
```

**What gets installed:**
- Flask 2.3.2 - Web framework
- NLTK 3.8.1 - Natural Language Processing
- spaCy 3.5.0 - Advanced NLP (prepared for future use)
- scikit-learn 1.3.0 - Machine learning & vectorization
- numpy 1.24.3 - Numerical computing
- requests 2.31.0 - HTTP library

### Step 2: Verify Installation
```bash
python -c "import flask, nltk, sklearn; print('✓ All dependencies installed')"
```

---

## Running the Chatbot

### Option 1: Web UI (Recommended for Users)
```bash
python app.py
```
Then open: **http://localhost:5000**

**Features:**
- Beautiful chat interface
- Real-time confidence scores
- View all FAQs
- Clear chat button
- Responsive design

### Option 2: Command Line (Testing)
```bash
python test_chatbot.py
```

**Shows:**
- 7 different test scenarios
- Confidence scoring
- Top K matching
- Threshold sensitivity
- Conversation history
- FAQ management
- Edge cases

### Option 3: Code Examples
```bash
python examples.py
```

**Demonstrates:**
- Basic usage
- Custom FAQs
- Multiple matches
- Logging & analytics
- Threshold tuning
- Error handling
- Library integration

---

## Project Structure

```
chatbot/
│
├── Core Modules
│   ├── faq_data.py          # FAQ database (10 samples)
│   ├── preprocessor.py      # NLP preprocessing
│   ├── matcher.py           # Question matching engine
│   ├── chatbot.py           # Main orchestration
│   └── app.py               # Flask web server
│
├── Web Interface
│   ├── templates/
│   │   └── index.html       # Web UI
│   └── static/
│       └── style.css        # Styling
│
├── Testing & Examples
│   ├── test_chatbot.py      # Test suite (7 demos)
│   └── examples.py          # Integration examples (7 examples)
│
├── Documentation
│   ├── README.md            # Full documentation
│   ├── QUICKSTART.md        # Quick start guide
│   ├── SETUP.md             # This file
│   └── requirements.txt     # Dependencies
│
└── Runtime (auto-created)
    └── __pycache__/         # Python cache
```

---

## How It Works

### Architecture

```
User Question
    ↓
[Preprocessing] - Clean, tokenize, lemmatize
    ↓
[Vectorization] - Convert to TF-IDF vectors
    ↓
[Matching] - Calculate cosine similarity
    ↓
[Ranking] - Sort by similarity score
    ↓
[Filtering] - Apply threshold
    ↓
[Response] - Return best match or "no match"
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Preprocessing** | NLTK | Text normalization |
| **Vectorization** | scikit-learn TF-IDF | Convert text to vectors |
| **Similarity** | cosine_similarity | Compare vectors |
| **Web Framework** | Flask | REST API & web UI |
| **ML Library** | scikit-learn | Vector operations |

---

## Configuration

### Similarity Threshold
Controls how strict matching is (0-1 scale):

```python
# In app.py or your code:
chatbot = FAQChatbot(similarity_threshold=0.25)
```

**Recommended values:**
- 0.1-0.15: Very permissive (lots of matches)
- 0.2-0.3: Balanced (recommended)
- 0.4-0.5: Strict (few matches)
- 0.6+: Very strict (rarely matches)

### Adding Custom FAQs

Edit `faq_data.py`:
```python
FAQ_DATA = [
    {
        "id": 1,
        "question": "Your question here?",
        "answer": "Your answer here.",
        "keywords": ["keyword1", "keyword2"]
    },
    # ... more FAQs
]
```

Or programmatically:
```python
chatbot.add_faq(
    question="How do I reset my password?",
    answer="Click 'Forgot Password' on the login page.",
    keywords=["password", "reset"]
)
```

---

## API Reference

### Chat Endpoint
```
POST http://localhost:5000/api/chat

Request:  {"message": "What is your return policy?"}
Response: {
  "response": "We offer a 30-day money-back guarantee...",
  "confidence": 0.92,
  "matched_question": "What is your return policy?",
  "status": "success"
}
```

### Get All FAQs
```
GET http://localhost:5000/api/faqs

Response: {
  "faqs": [...],
  "total": 10
}
```

### Get Top Matches
```
POST http://localhost:5000/api/top-matches

Request:  {"query": "shipping", "top_k": 3}
Response: {
  "matches": [...],
  "count": 3
}
```

### Full API Documentation
See `README.md` for complete API documentation.

---

## Troubleshooting

### Issue: "No module named 'nltk'"
**Solution:** Reinstall NLTK
```bash
pip install nltk --upgrade
```

### Issue: "Port 5000 already in use"
**Solution:** Change port in `app.py`
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: "No NLTK data found"
**Solution:** Download manually
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

### Issue: Low matching accuracy
**Troubleshooting:**
1. Lower the similarity threshold (0.2 instead of 0.4)
2. Expand FAQ database
3. Check if user questions are similar to FAQ questions
4. Review preprocessor settings

---

## Performance Tips

1. **Precompute vectors**: For large FAQ databases, cache TF-IDF vectors
2. **Batch processing**: Use top_k matching for better performance
3. **Indexing**: For 1000+ FAQs, consider adding Elasticsearch
4. **Caching**: Cache frequently asked questions
5. **Async API**: Use async/await for concurrent requests

---

## Next Steps

1. **Test the chatbot:**
   ```bash
   python test_chatbot.py
   ```

2. **Run the web UI:**
   ```bash
   python app.py
   ```

3. **View examples:**
   ```bash
   python examples.py
   ```

4. **Read documentation:**
   - Quick Start: `QUICKSTART.md`
   - Full Docs: `README.md`

---

## Support & Documentation

- **Quick Start**: `QUICKSTART.md` (3-minute setup)
- **Full Docs**: `README.md` (comprehensive guide)
- **Examples**: `examples.py` (code examples)
- **Tests**: `test_chatbot.py` (test suite)
- **Web UI**: `http://localhost:5000` (when running)

---

## What You Can Do Now

✅ Answer FAQ questions with confidence scores
✅ Get multiple matching answers
✅ Adjust matching sensitivity
✅ Add new FAQs dynamically
✅ Track conversation history
✅ Integrate with REST API
✅ Deploy to production
✅ Customize and extend

---

## System Requirements

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, Linux
- **RAM**: Minimum 512MB, recommended 2GB
- **Disk**: 100MB+ for dependencies
- **Network**: Required for initial setup

---

**Status**: ✅ Complete and ready to use!

For questions or issues, refer to the README or modify the code to suit your needs.
