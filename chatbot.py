"""
Main chatbot engine that orchestrates FAQ matching and response generation
"""

from faq_data import get_all_faqs
from matcher import QuestionMatcher
from preprocessor import get_preprocessor

class FAQChatbot:
    """Main chatbot class for handling user queries and returning FAQ answers"""
    
    def __init__(self, similarity_threshold=0.2):
        """
        Initialize the chatbot
        
        Args:
            similarity_threshold: Minimum similarity score to consider a match
        """
        self.faqs = get_all_faqs()
        self.matcher = QuestionMatcher(self.faqs)
        self.preprocessor = get_preprocessor()
        self.similarity_threshold = similarity_threshold
        self.conversation_history = []
    
    def get_response(self, user_input):
        """
        Get a response for user input
        
        Args:
            user_input: The user's question
        
        Returns:
            Dictionary with 'response', 'confidence', 'question' keys
        """
        # Add to conversation history
        self.conversation_history.append({
            'user_input': user_input,
            'type': 'user'
        })
        
        # Find matching FAQ
        match = self.matcher.match_question(
            user_input, 
            threshold=self.similarity_threshold
        )
        
        if match:
            response = {
                'response': match['answer'],
                'confidence': match['score'],
                'matched_question': match['question'],
                'status': 'success'
            }
            # Add to history
            self.conversation_history.append({
                'response': response['response'],
                'confidence': response['confidence'],
                'type': 'bot'
            })
        else:
            response = {
                'response': "I'm sorry, I couldn't find a matching FAQ for your question. Please rephrase or contact our support team at support@example.com",
                'confidence': 0.0,
                'matched_question': None,
                'status': 'no_match'
            }
            # Add to history
            self.conversation_history.append({
                'response': response['response'],
                'type': 'bot'
            })
        
        return response
    
    def get_top_matches(self, user_input, top_k=3):
        """
        Get top K FAQ matches for a user query
        
        Args:
            user_input: The user's question
            top_k: Number of top matches
        
        Returns:
            List of matching FAQs with scores
        """
        return self.matcher.get_top_matches(
            user_input,
            top_k=top_k,
            threshold=0.1
        )
    
    def set_threshold(self, threshold):
        """Set similarity threshold for matching"""
        self.similarity_threshold = threshold
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
    
    def get_conversation_history(self):
        """Get the conversation history"""
        return self.conversation_history
    
    def get_all_faqs(self):
        """Get all available FAQs"""
        return self.faqs
    
    def add_faq(self, question, answer, keywords=None):
        """
        Add a new FAQ and retrain the matcher
        
        Args:
            question: The FAQ question
            answer: The FAQ answer
            keywords: Optional list of keywords
        """
        from faq_data import add_faq
        new_faq = add_faq(question, answer, keywords)
        
        # Retrain matcher with updated FAQs
        self.faqs = get_all_faqs()
        self.matcher = QuestionMatcher(self.faqs)
        
        return new_faq


# Global chatbot instance
_chatbot = None

def get_chatbot(threshold=0.2):
    """Get or create global chatbot instance"""
    global _chatbot
    if _chatbot is None:
        _chatbot = FAQChatbot(similarity_threshold=threshold)
    return _chatbot

def create_new_chatbot(threshold=0.2):
    """Create a new chatbot instance"""
    return FAQChatbot(similarity_threshold=threshold)
