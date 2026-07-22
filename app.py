"""
Flask web application for the FAQ Chatbot
"""

from flask import Flask, render_template, request, jsonify
from chatbot import get_chatbot
import json

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Initialize chatbot
chatbot = get_chatbot(threshold=0.2)

@app.route('/')
def home():
    """Render home page"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    API endpoint for chat messages
    
    Expects JSON: {"message": "user question"}
    Returns JSON: {"response": "answer", "confidence": score, ...}
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'error': 'Empty message'
            }), 400
        
        # Get chatbot response
        response = chatbot.get_response(user_message)
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs"""
    try:
        faqs = chatbot.get_all_faqs()
        return jsonify({
            'faqs': faqs,
            'total': len(faqs)
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/top-matches', methods=['POST'])
def top_matches():
    """
    Get top matching FAQs for a query
    
    Expects JSON: {"query": "user question", "top_k": 3}
    """
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        top_k = data.get('top_k', 3)
        
        if not query:
            return jsonify({
                'error': 'Empty query'
            }), 400
        
        matches = chatbot.get_top_matches(query, top_k=top_k)
        
        # Format for response
        formatted_matches = []
        for match in matches:
            formatted_matches.append({
                'question': match['question'],
                'answer': match['answer'],
                'confidence': match['score']
            })
        
        return jsonify({
            'matches': formatted_matches,
            'count': len(formatted_matches)
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/reset', methods=['POST'])
def reset_chat():
    """Reset conversation history"""
    try:
        chatbot.reset_conversation()
        return jsonify({
            'message': 'Conversation reset'
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/threshold', methods=['POST'])
def set_threshold():
    """
    Set similarity threshold
    
    Expects JSON: {"threshold": 0.2}
    """
    try:
        data = request.get_json()
        threshold = data.get('threshold', 0.2)
        
        if not (0 <= threshold <= 1):
            return jsonify({
                'error': 'Threshold must be between 0 and 1'
            }), 400
        
        chatbot.set_threshold(threshold)
        
        return jsonify({
            'message': f'Threshold set to {threshold}'
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'total_faqs': len(chatbot.get_all_faqs())
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    print("Starting FAQ Chatbot...")
    print(f"Loaded {len(chatbot.get_all_faqs())} FAQs")
    print("Flask app running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
