"""
Question matching module using cosine similarity and TF-IDF
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from preprocessor import get_preprocessor

class QuestionMatcher:
    """Class for matching user questions to FAQ questions using cosine similarity"""
    
    def __init__(self, faqs):
        """
        Initialize matcher with FAQ data
        
        Args:
            faqs: List of FAQ dictionaries with 'question' and 'answer' keys
        """
        self.faqs = faqs
        self.preprocessor = get_preprocessor()
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            max_features=1000,
            ngram_range=(1, 2)
        )
        
        # Preprocess FAQ questions
        self.faq_texts = [faq['question'] for faq in faqs]
        self.faq_vectors = self.vectorizer.fit_transform(self.faq_texts)
    
    def match_question(self, user_question, threshold=0.2):
        """
        Find the best matching FAQ for a user question
        
        Args:
            user_question: The user's question string
            threshold: Minimum similarity score (0-1) to consider a match
        
        Returns:
            Dictionary with 'faq', 'score', and 'answer' keys, or None if no good match
        """
        try:
            # Vectorize user question
            user_vector = self.vectorizer.transform([user_question])
            
            # Calculate cosine similarity with all FAQs
            similarities = cosine_similarity(user_vector, self.faq_vectors)[0]
            
            # Find the best match
            best_idx = np.argmax(similarities)
            best_score = similarities[best_idx]
            
            # Return result if above threshold
            if best_score >= threshold:
                faq = self.faqs[best_idx]
                return {
                    'faq': faq,
                    'score': float(best_score),
                    'answer': faq['answer'],
                    'question': faq['question']
                }
            else:
                return None
        
        except Exception as e:
            print(f"Error matching question: {e}")
            return None
    
    def get_top_matches(self, user_question, top_k=3, threshold=0.1):
        """
        Get top K matching FAQs
        
        Args:
            user_question: The user's question string
            top_k: Number of top matches to return
            threshold: Minimum similarity score
        
        Returns:
            List of dictionaries with 'faq', 'score', and 'answer' keys
        """
        try:
            user_vector = self.vectorizer.transform([user_question])
            similarities = cosine_similarity(user_vector, self.faq_vectors)[0]
            
            # Get top K indices
            top_indices = np.argsort(similarities)[-top_k:][::-1]
            
            results = []
            for idx in top_indices:
                score = similarities[idx]
                if score >= threshold:
                    faq = self.faqs[idx]
                    results.append({
                        'faq': faq,
                        'score': float(score),
                        'answer': faq['answer'],
                        'question': faq['question']
                    })
            
            return results
        
        except Exception as e:
            print(f"Error getting top matches: {e}")
            return []
    
    def get_similarity_scores(self, user_question):
        """
        Get similarity scores for all FAQs
        
        Args:
            user_question: The user's question string
        
        Returns:
            List of tuples (faq, score) sorted by score (descending)
        """
        try:
            user_vector = self.vectorizer.transform([user_question])
            similarities = cosine_similarity(user_vector, self.faq_vectors)[0]
            
            results = []
            for idx, faq in enumerate(self.faqs):
                results.append((faq, similarities[idx]))
            
            # Sort by score descending
            results.sort(key=lambda x: x[1], reverse=True)
            return results
        
        except Exception as e:
            print(f"Error calculating similarity scores: {e}")
            return []
