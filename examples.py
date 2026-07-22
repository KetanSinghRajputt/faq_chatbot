"""
Example: Integrating the FAQ Chatbot in Your Own Application
Shows how to use the chatbot without the Flask web UI
"""

from chatbot import FAQChatbot, create_new_chatbot
from faq_data import add_faq

def example_1_basic_usage():
    """Example 1: Basic chatbot usage"""
    print("=" * 60)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 60)
    
    # Create a chatbot instance
    chatbot = create_new_chatbot(similarity_threshold=0.25)
    
    # Ask a question
    user_question = "Can I return my order?"
    response = chatbot.get_response(user_question)
    
    print(f"\nUser: {user_question}")
    print(f"\nChatbot: {response['response']}")
    print(f"\nConfidence: {response['confidence']:.1%}")
    print(f"Matched Question: {response['matched_question']}")

def example_2_with_custom_faqs():
    """Example 2: Create chatbot with custom FAQs"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Custom FAQs")
    print("=" * 60)
    
    # Create chatbot
    chatbot = create_new_chatbot()
    
    # Add custom FAQs for a restaurant
    print("\nAdding custom FAQs for a restaurant...")
    
    chatbot.add_faq(
        question="What are your operating hours?",
        answer="We're open Monday to Friday 11 AM - 10 PM, Saturday 12 PM - 11 PM, and closed on Sundays.",
        keywords=["hours", "open", "close", "timing"]
    )
    
    chatbot.add_faq(
        question="Do you take reservations?",
        answer="Yes, we accept reservations for groups of 6 or more. Please call us at (555) 123-4567.",
        keywords=["reservation", "booking", "table"]
    )
    
    chatbot.add_faq(
        question="Do you have vegetarian options?",
        answer="Absolutely! We have a full vegetarian menu with over 15 options.",
        keywords=["vegetarian", "vegan", "dietary"]
    )
    
    print(f"Total FAQs: {len(chatbot.get_all_faqs())}")
    
    # Test it
    test_q = "What time do you close?"
    response = chatbot.get_response(test_q)
    print(f"\nQ: {test_q}")
    print(f"A: {response['response']}")

def example_3_multiple_matches():
    """Example 3: Get multiple matching answers"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Multiple Matches")
    print("=" * 60)
    
    chatbot = create_new_chatbot()
    
    query = "shipping and delivery"
    print(f"\nQuery: '{query}'")
    print("\nTop 3 Matching FAQs:")
    print("-" * 60)
    
    matches = chatbot.get_top_matches(query, top_k=3)
    
    for i, match in enumerate(matches, 1):
        print(f"\n{i}. Question: {match['question']}")
        print(f"   Confidence: {match['score']:.1%}")
        print(f"   Answer: {match['answer'][:80]}...")

def example_4_integration_with_logging():
    """Example 4: Integration with logging and analytics"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Logging and Analytics")
    print("=" * 60)
    
    import json
    from datetime import datetime
    
    chatbot = create_new_chatbot()
    
    # Simulate a conversation
    user_inputs = [
        "What's your return policy?",
        "How long does shipping take?",
        "Can I track my order?",
        "What payment methods do you accept?"
    ]
    
    conversation_log = {
        "timestamp": datetime.now().isoformat(),
        "messages": []
    }
    
    print("\nSimulating conversation...")
    for user_input in user_inputs:
        response = chatbot.get_response(user_input)
        
        # Log the interaction
        conversation_log["messages"].append({
            "user": user_input,
            "bot": response['response'],
            "confidence": response['confidence'],
            "matched_question": response['matched_question']
        })
        
        print(f"✓ Logged: {user_input} (confidence: {response['confidence']:.0%})")
    
    # Display conversation log
    print("\nConversation Log:")
    print(json.dumps(conversation_log, indent=2))

def example_5_threshold_tuning():
    """Example 5: Finding the right threshold"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Threshold Tuning")
    print("=" * 60)
    
    test_question = "Do you have refunds?"
    
    print(f"\nTesting question: '{test_question}'")
    print("\nThreshold Results:")
    print("-" * 60)
    print(f"{'Threshold':<12} {'Match Status':<20} {'Confidence':<15}")
    print("-" * 60)
    
    for threshold in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
        chatbot = create_new_chatbot(similarity_threshold=threshold)
        response = chatbot.get_response(test_question)
        
        status = "✓ MATCHED" if response['status'] == 'success' else "✗ NO MATCH"
        confidence = f"{response['confidence']:.1%}" if response['confidence'] > 0 else "N/A"
        
        print(f"{threshold:<12} {status:<20} {confidence:<15}")

def example_6_error_handling():
    """Example 6: Error handling and edge cases"""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Error Handling")
    print("=" * 60)
    
    chatbot = create_new_chatbot()
    
    test_cases = [
        ("", "Empty question"),
        ("What?", "Very short question"),
        ("xyz abc def ghi", "Unrelated words"),
        ("a" * 200, "Very long question"),
    ]
    
    print("\nTesting edge cases:")
    print("-" * 60)
    
    for question, description in test_cases:
        try:
            if question:
                response = chatbot.get_response(question)
                print(f"\n✓ {description}")
                print(f"  Status: {response['status']}")
                print(f"  Confidence: {response['confidence']:.1%}")
            else:
                print(f"\n✓ {description}")
                print(f"  (Skipped - empty input)")
        except Exception as e:
            print(f"\n✗ {description}")
            print(f"  Error: {str(e)}")

def example_7_programmatic_api():
    """Example 7: Using chatbot as a library"""
    print("\n" + "=" * 60)
    print("EXAMPLE 7: Chatbot as a Library")
    print("=" * 60)
    
    print("""
    Use the chatbot in your own code:
    
    from chatbot import create_new_chatbot
    
    # Initialize
    chatbot = create_new_chatbot(similarity_threshold=0.25)
    
    # Get response
    response = chatbot.get_response("user question")
    
    # Access response fields
    answer = response['response']
    confidence = response['confidence']
    matched_q = response['matched_question']
    status = response['status']
    
    # Get multiple matches
    matches = chatbot.get_top_matches("query", top_k=5)
    
    # View all FAQs
    all_faqs = chatbot.get_all_faqs()
    
    # Add new FAQ
    chatbot.add_faq("Q?", "A.", ["keywords"])
    
    # Reset conversation
    chatbot.reset_conversation()
    """)

def main():
    """Run all examples"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 12 + "FAQ CHATBOT - INTEGRATION EXAMPLES" + " " * 12 + "║")
    print("╚" + "=" * 58 + "╝")
    
    try:
        example_1_basic_usage()
        example_2_with_custom_faqs()
        example_3_multiple_matches()
        example_4_integration_with_logging()
        example_5_threshold_tuning()
        example_6_error_handling()
        example_7_programmatic_api()
        
        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error in examples: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
