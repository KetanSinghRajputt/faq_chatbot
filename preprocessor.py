"""
NLP preprocessing module for text normalization and tokenization
"""

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import string
import re

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

class TextPreprocessor:
    """Class for preprocessing text using NLTK"""
    
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.punctuation = set(string.punctuation)
    
    def clean_text(self, text):
        """
        Clean text by converting to lowercase and removing special characters
        """
        # Convert to lowercase
        text = text.lower()
        # Remove URLs
        text = re.sub(r'http\S+|www.\S+', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def tokenize(self, text):
        """
        Tokenize text into words
        """
        text = self.clean_text(text)
        tokens = word_tokenize(text)
        return tokens
    
    def remove_stopwords(self, tokens):
        """
        Remove common stopwords from tokens
        """
        return [token for token in tokens if token not in self.stop_words 
                and token not in self.punctuation]
    
    def lemmatize(self, tokens):
        """
        Lemmatize tokens to their base form
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def preprocess(self, text):
        """
        Complete preprocessing pipeline:
        1. Clean text
        2. Tokenize
        3. Remove stopwords
        4. Lemmatize
        """
        tokens = self.tokenize(text)
        tokens = self.remove_stopwords(tokens)
        tokens = self.lemmatize(tokens)
        return tokens
    
    def preprocess_to_string(self, text):
        """
        Preprocess and return as space-separated string
        """
        tokens = self.preprocess(text)
        return ' '.join(tokens)
    
    def get_tokens_for_similarity(self, text):
        """
        Get cleaned tokens for similarity matching
        """
        return self.preprocess(text)


# Global preprocessor instance
_preprocessor = None

def get_preprocessor():
    """Get or create global preprocessor instance"""
    global _preprocessor
    if _preprocessor is None:
        _preprocessor = TextPreprocessor()
    return _preprocessor
