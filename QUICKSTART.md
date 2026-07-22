# Quick Start Guide - FAQ Chatbot

## 🚀 Getting Started in 3 Minutes

### Step 1: Install Dependencies
```bash
cd c:\Users\kr420\Desktop\chatbot
pip install -r requirements.txt
```

### Step 2: Run the Chatbot Web UI
```bash
python app.py
```

You should see:
```
Starting FAQ Chatbot...
Loaded 10 FAQs
Flask app running on http://localhost:5000
```

### Step 3: Open in Browser
Visit **http://localhost:5000** in your web browser

---

## 🧪 Quick Testing

### Test 1: Run the Demo Script
```bash
python test_chatbot.py
```

This demonstrates:
- Basic Q&A
- Confidence scoring
- Top K matching
- Threshold sensitivity
- Conversation history

### Test 2: Try Example Questions
Try these questions in the web UI:
- "What is your return policy?"
- "How long does shipping take?"
- "How do I contact support?"
- "Is my data secure?"
- "Do you ship internationally?"

---

## 📝 Project Files Overview

| File | Purpose |
|------|---------|
| `faq_data.py` | FAQ database with 10 sample questions |
| `preprocessor.py` | NLP preprocessing (tokenize, clean, lemmatize) |
| `matcher.py` | Question matching using TF-IDF + cosine similarity |
| `chatbot.py` | Main chatbot engine |
| `app.py` | Flask web application |
| `templates/index.html` | Web UI |
| `static/style.css` | Styling |
| `test_chatbot.py` | Test and demo script |
| `README.md` | Full documentation |

---

## 🎯 Key Features

✅ **NLP-Powered Matching**: Uses TF-IDF vectorization and cosine similarity
✅ **Web UI**: Beautiful, responsive chat interface
✅ **REST API**: Full API for integration
✅ **Confidence Scores**: See how confident the match is (0-100%)
✅ **Extensible**: Easy to add new FAQs
✅ **Configurable**: Adjust similarity threshold for sensitivity

---

## 🔧 Customization

### Add More FAQs
Edit `faq_data.py`:
```python
FAQ_DATA = [
    {
        "id": 11,
        "question": "Your question?",
        "answer": "Your answer.",
        "keywords": ["keyword1", "keyword2"]
    },
    # ... more FAQs
]
```

### Adjust Matching Sensitivity
In `app.py`, change the threshold:
```python
chatbot = get_chatbot(threshold=0.3)  # 0.1-0.5 range recommended
```

- **0.1**: More permissive (shows loosely related answers)
- **0.3**: Moderate (balanced)
- **0.5**: Strict (only very similar questions)

---

## 📊 API Endpoints

### Chat
**POST** `http://localhost:5000/api/chat`
```json
{"message": "What is your return policy?"}
```

### View All FAQs
**GET** `http://localhost:5000/api/faqs`

### Get Top Matches
**POST** `http://localhost:5000/api/top-matches`
```json
{"query": "shipping", "top_k": 3}
```

### Reset Chat
**POST** `http://localhost:5000/api/reset`

---

## 💡 How It Works

1. **User asks a question**
2. **Preprocessing**: Text is cleaned, tokenized, and lemmatized
3. **Vectorization**: Question converted to TF-IDF vector
4. **Matching**: Compared with all FAQ vectors using cosine similarity
5. **Response**: Best match returned if confidence > threshold
6. **UI Update**: Answer displayed with confidence score

---

## 🐛 Troubleshooting

### Port Already in Use
If port 5000 is busy, modify `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### NLTK Data Not Found
The script automatically downloads required data on first run. If issues persist:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

### Low Match Accuracy
- Increase FAQ dataset
- Lower the threshold
- Test with the exact FAQ questions first

---

## 📚 Sample FAQ Questions

The chatbot comes pre-loaded with 10 FAQs about:
1. Return policy
2. Shipping times
3. Customer support
4. Payment methods
5. Security
6. Order cancellation
7. International shipping
8. Warranty
9. Order tracking
10. Pricing

---

## Next Steps

1. ✅ Install and run the chatbot
2. ✅ Test with the demo script
3. ✅ Try the web UI
4. ✅ Add your own FAQs
5. ✅ Integrate the API into your application

---

## Support

Refer to `README.md` for complete documentation.
