"""
Test and demo script for the FAQ Chatbot
Shows various ways to use the chatbot programmatically
"""

from chatbot import FAQChatbot, get_chatbot
from faq_data import get_all_faqs

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def demo_basic_usage():
    """Demonstrate basic chatbot usage"""
    print_section("1. Basic Chat Usage")
    
    chatbot = FAQChatbot(similarity_threshold=0.2)
    
    test_questions = [
        "What is your return policy?",
        "How long does shipping take?",
        "Do you have customer support?",
        "Can I return my order?",
        "Do you ship to Europe?",
        "What payment methods do you accept?",
        "When will my package arrive?",
        "How can I contact support?",
        "Is my data secure?",
        "What's the warranty on your products?"
    ]
    
    for question in test_questions:
        response = chatbot.get_response(question)
        print(f"Q: {question}")
        print(f"A: {response['response'][:100]}...")
        print(f"   Confidence: {response['confidence']:.2%}")
        if response['matched_question']:
            print(f"   Matched: {response['matched_question']}")
        print()

def demo_top_matches():
    """Demonstrate getting top K matches"""
    print_section("2. Top K Matches")
    
    chatbot = FAQChatbot()
    
    test_queries = [
        "shipping and delivery",
        "money back guarantee",
        "how to contact support"
    ]
    
    for query in test_queries:
        print(f"Query: {query}")
        matches = chatbot.get_top_matches(query, top_k=3)
        
        for i, match in enumerate(matches, 1):
            print(f"  {i}. {match['question']}")
            print(f"     Confidence: {match['score']:.2%}")
            print(f"     Answer: {match['answer'][:60]}...\n")

def demo_threshold_sensitivity():
    """Demonstrate how threshold affects matching"""
    print_section("3. Threshold Sensitivity")
    
    test_question = "Can I get my money back?"
    
    thresholds = [0.1, 0.3, 0.5, 0.7]
    
    for threshold in thresholds:
        chatbot = FAQChatbot(similarity_threshold=threshold)
        response = chatbot.get_response(test_question)
        
        print(f"Threshold: {threshold}")
        if response['status'] == 'success':
            print(f"  ✓ Match found: {response['matched_question']}")
            print(f"  Confidence: {response['confidence']:.2%}")
        else:
            print(f"  ✗ No match found")
        print()

def demo_similarity_scores():
    """Show all similarity scores for a question"""
    print_section("4. Detailed Similarity Scores")
    
    chatbot = FAQChatbot()
    test_question = "How do I return something?"
    
    print(f"Query: {test_question}\n")
    print(f"{'FAQ Question':<40} {'Similarity':>12}")
    print("-" * 53)
    
    faqs = get_all_faqs()
    for faq in faqs:
        matches = chatbot.get_top_matches(test_question, top_k=1, threshold=0)
        # Get all scores
        scores = chatbot.matcher.get_similarity_scores(test_question)
        
        for f, score in scores:
            print(f"{f['question']:<40} {score:>12.2%}")

def demo_conversation_history():
    """Demonstrate conversation history tracking"""
    print_section("5. Conversation History")
    
    chatbot = FAQChatbot()
    
    questions = [
        "What's your return policy?",
        "How long does shipping take?",
        "Do you ship internationally?"
    ]
    
    for q in questions:
        chatbot.get_response(q)
    
    print("Conversation History:")
    print("-" * 60)
    history = chatbot.get_conversation_history()
    
    for i, entry in enumerate(history, 1):
        msg_type = entry['type'].upper()
        msg = entry.get('response', entry.get('user_input', ''))[:60]
        print(f"{i}. [{msg_type}] {msg}...")

def demo_faq_management():
    """Demonstrate adding new FAQs"""
    print_section("6. FAQ Management")
    
    chatbot = FAQChatbot()
    
    print(f"Initial FAQ count: {len(chatbot.get_all_faqs())}")
    
    # Add new FAQ
    new_faq = chatbot.add_faq(
        question="How do I apply a discount code?",
        answer="You can apply discount codes at checkout. Enter the code in the 'Promo Code' field and click 'Apply'.",
        keywords=["discount", "promo", "code"]
    )
    
    print(f"Added new FAQ: {new_faq['question']}")
    print(f"New FAQ count: {len(chatbot.get_all_faqs())}")
    
    # Test the new FAQ
    response = chatbot.get_response("Do you have discount codes?")
    print(f"\nTesting new FAQ:")
    print(f"Q: Do you have discount codes?")
    print(f"A: {response['response']}")
    print(f"Confidence: {response['confidence']:.2%}")

def demo_edge_cases():
    """Demonstrate handling of edge cases"""
    print_section("7. Edge Cases")
    
    chatbot = FAQChatbot(similarity_threshold=0.2)
    
    edge_cases = [
        "",  # Empty question
        "xyz abc def",  # Unrelated words
        "!@#$%^&*()",  # Special characters
        "a" * 100,  # Very long input
        "RETURN REFUND MONEY BACK",  # ALL CAPS
    ]
    
    for i, question in enumerate(edge_cases, 1):
        print(f"Test {i}: {question[:50]}...")
        try:
            if question:
                response = chatbot.get_response(question)
                print(f"  Status: {response['status']}")
                print(f"  Response: {response['response'][:60]}...")
            else:
                print(f"  Status: Empty question (skipped)")
        except Exception as e:
            print(f"  Error: {e}")
        print()

def main():
    """Run all demonstrations"""
    print("\n" + "="*60)
    print("  FAQ CHATBOT - DEMO AND TEST SUITE")
    print("="*60)
    
    try:
        # Run all demos
        demo_basic_usage()
        demo_top_matches()
        demo_threshold_sensitivity()
        demo_similarity_scores()
        demo_conversation_history()
        demo_faq_management()
        demo_edge_cases()
        
        print_section("Demo Complete!")
        print("✓ All tests completed successfully!\n")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
