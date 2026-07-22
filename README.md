# FAQ Chatbot

A intelligent FAQ chatbot that uses NLP techniques to match user questions with predefined FAQ answers. The chatbot uses TF-IDF vectorization and cosine similarity to find the best matching answer.

## Features

- **NLP Preprocessing**: Uses NLTK for text tokenization, stopword removal, and lemmatization
- **Smart Question Matching**: Uses TF-IDF vectorization and cosine similarity for accurate matching
- **Web UI**: Beautiful Flask-based chat interface
- **REST API**: Full REST API for integration
- **Configurable Threshold**: Adjust similarity threshold for matching sensitivity
- **Conversation History**: Tracks chat history
- **Extensible FAQ Database**: Easy to add new FAQs

## Project Structure

```
chatbot/
├── faq_data.py           # FAQ dataset and management
├── preprocessor.py       # NLP preprocessing module
├── matcher.py            # Question matching engine (cosine similarity)
├── chatbot.py            # Main chatbot orchestration
├── app.py                # Flask web application
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html        # Web UI
├── static/
│   └── style.css         # Styling
└── test_chatbot.py       # Testing and demo script
```

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone/Navigate to the project directory**
```bash
cd chatbot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download NLTK data** (done automatically on first run)
The preprocessor will automatically download required NLTK data.

## Usage

### Web Interface

1. **Start the Flask server**
```bash
python app.py
```

2. **Open your browser**
Navigate to `http://localhost:5000`

3. **Interact with the chatbot**
- Type your question in the input box
- Click "Send" or press Enter
- View confidence scores and matched questions
- Use "View FAQs" to see all available FAQs
- Use "Clear Chat" to reset conversation

### Python API

```python
from chatbot import FAQChatbot

# Create chatbot instance
chatbot = FAQChatbot(similarity_threshold=0.2)

# Get response for a question
response = chatbot.get_response("What is your return policy?")
print(response['response'])
print(f"Confidence: {response['confidence']:.2f}")

# Get top 3 matches
matches = chatbot.get_top_matches("How do I track my order?", top_k=3)
for match in matches:
    print(f"- {match['question']} (confidence: {match['score']:.2f})")

# Add new FAQ
chatbot.add_faq(
    question="How do I reset my password?",
    answer="You can reset your password from the login page by clicking 'Forgot Password'.",
    keywords=["password", "reset", "account"]
)
```

### REST API Endpoints

#### Chat Endpoint
**POST** `/api/chat`
```json
Request:
{
  "message": "What is your return policy?"
}

Response:
{
  "response": "We offer a 30-day money-back guarantee...",
  "confidence": 0.92,
  "matched_question": "What is your return policy?",
  "status": "success"
}
```

#### Get All FAQs
**GET** `/api/faqs`
```json
Response:
{
  "faqs": [...],
  "total": 10
}
```

#### Get Top Matches
**POST** `/api/top-matches`
```json
Request:
{
  "query": "shipping information",
  "top_k": 3
}

Response:
{
  "matches": [...],
  "count": 3
}
```

#### Set Similarity Threshold
**POST** `/api/threshold`
```json
Request:
{
  "threshold": 0.3
}

Response:
{
  "message": "Threshold set to 0.3"
}
```

#### Reset Conversation
**POST** `/api/reset`

#### Health Check
**GET** `/api/health`

## Testing

Run the test script to see the chatbot in action:

```bash
python test_chatbot.py
```

This will demonstrate:
- Basic question answering
- Confidence scoring
- Top K matching
- Multiple question variations

## Configuration

### Adjust Similarity Threshold

The similarity threshold determines how strict the matching is (0-1 scale):

- **0.1-0.2**: More permissive, shows answers even for loosely related questions
- **0.3-0.5**: Moderate, balances precision and recall
- **0.6+**: Strict, only shows answers for very similar questions

```python
chatbot = FAQChatbot(similarity_threshold=0.3)
```

### Add Custom FAQs

Edit `faq_data.py` to add more FAQ entries:

```python
FAQ_DATA = [
    {
        "id": 11,
        "question": "Your question here?",
        "answer": "Your answer here.",
        "keywords": ["keyword1", "keyword2"]
    },
    # ... more FAQs
]
```

## How It Works

### 1. **Text Preprocessing**
- Convert to lowercase
- Tokenization using NLTK
- Remove stopwords (common words like "the", "is", etc.)
- Lemmatization (convert words to base form)

### 2. **Vectorization**
- Uses TF-IDF (Term Frequency-Inverse Document Frequency)
- Converts text to numerical vectors
- Considers 1-grams and 2-grams (individual words and word pairs)

### 3. **Similarity Matching**
- Calculates cosine similarity between user question and all FAQ questions
- Returns the FAQ with highest similarity score
- Only returns answer if score exceeds threshold

### 4. **Response Generation**
- Returns the best matching FAQ answer
- Includes confidence score
- Shows which FAQ question was matched

## Performance Tips

1. **Tune the threshold**: Lower threshold = more matches but lower accuracy
2. **Expand FAQ dataset**: More FAQs = better coverage
3. **Use specific keywords**: Add keywords to FAQs for better matching
4. **Improve preprocessing**: Customize preprocessor for domain-specific terms

## Troubleshooting

### No NLTK data found
```
NLTK data will be automatically downloaded on first run.
If issues persist, manually download:
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

### Low accuracy
- Increase FAQ dataset
- Lower similarity threshold
- Ensure FAQs cover common user questions

### Slow responses
- Reduce number of FAQs if very large dataset
- Optimize preprocessor
- Consider caching vectorized FAQs

## Future Enhancements

- [ ] Intent classification for better question understanding
- [ ] Multi-language support
- [ ] Machine learning-based ranking
- [ ] User feedback loop for continuous improvement
- [ ] Spell correction for user queries
- [ ] Context-aware responses
- [ ] Integration with external knowledge bases
- [ ] Sentiment analysis for user satisfaction

## Technologies Used

- **Flask**: Web framework
- **NLTK**: Natural Language Processing
- **spaCy**: NLP library (prepared for future use)
- **scikit-learn**: Machine learning and vectorization
- **TF-IDF**: Text vectorization
- **Cosine Similarity**: Vector similarity measurement

## License

MIT License

## Support

For issues or questions, please refer to the code documentation or contact support.
