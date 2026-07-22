"""
FAQ dataset module containing questions and answers
"""

# Sample FAQ dataset - can be extended or loaded from external sources
FAQ_DATA = [
    {
        "id": 1,
        "question": "What is your return policy?",
        "answer": "We offer a 30-day money-back guarantee. If you're not satisfied with your purchase, return it within 30 days for a full refund, no questions asked.",
        "keywords": ["return", "refund", "money back", "exchange"]
    },
    {
        "id": 2,
        "question": "How long does shipping take?",
        "answer": "Standard shipping takes 5-7 business days. Express shipping is available for 2-3 business day delivery. Orders are typically processed within 24 hours.",
        "keywords": ["shipping", "delivery", "time", "days"]
    },
    {
        "id": 3,
        "question": "Do you offer customer support?",
        "answer": "Yes! Our customer support team is available 24/7 via email at support@example.com, live chat on our website, or phone at 1-800-SUPPORT. We typically respond within 2 hours.",
        "keywords": ["support", "help", "contact", "customer service"]
    },
    {
        "id": 4,
        "question": "What payment methods do you accept?",
        "answer": "We accept all major credit cards (Visa, Mastercard, American Express), PayPal, Apple Pay, Google Pay, and bank transfers for orders over $500.",
        "keywords": ["payment", "credit card", "PayPal", "method"]
    },
    {
        "id": 5,
        "question": "Is my personal information secure?",
        "answer": "Yes, your privacy is our top priority. We use 256-bit SSL encryption to protect all personal and payment information. We never share your data with third parties.",
        "keywords": ["secure", "privacy", "encryption", "safe"]
    },
    {
        "id": 6,
        "question": "Can I cancel my order?",
        "answer": "You can cancel your order within 24 hours of purchase for a full refund. After 24 hours, orders have already been processed and cannot be cancelled.",
        "keywords": ["cancel", "order", "cancellation"]
    },
    {
        "id": 7,
        "question": "Do you ship internationally?",
        "answer": "Yes, we ship to over 150 countries! International shipping rates vary by location. Please enter your address during checkout to see exact shipping costs.",
        "keywords": ["international", "worldwide", "ship", "countries"]
    },
    {
        "id": 8,
        "question": "What is your warranty policy?",
        "answer": "All products come with a 1-year manufacturer's warranty covering defects in materials and workmanship. Extended warranties are available for an additional fee.",
        "keywords": ["warranty", "guarantee", "defect", "coverage"]
    },
    {
        "id": 9,
        "question": "How do I track my order?",
        "answer": "Once your order ships, you'll receive a tracking number via email. You can use this number on our website or the carrier's website to track your package in real-time.",
        "keywords": ["track", "tracking", "order status", "package"]
    },
    {
        "id": 10,
        "question": "Are there any hidden fees?",
        "answer": "No, we're completely transparent about pricing. The price you see is the price you pay - no hidden fees or surprise charges at checkout.",
        "keywords": ["fee", "price", "cost", "charge"]
    }
]

def get_all_faqs():
    """Return all FAQ entries"""
    return FAQ_DATA

def get_faq_by_id(faq_id):
    """Get a specific FAQ by ID"""
    for faq in FAQ_DATA:
        if faq["id"] == faq_id:
            return faq
    return None

def add_faq(question, answer, keywords=None):
    """Add a new FAQ entry"""
    if keywords is None:
        keywords = []
    
    new_id = max([faq["id"] for faq in FAQ_DATA]) + 1
    new_faq = {
        "id": new_id,
        "question": question,
        "answer": answer,
        "keywords": keywords
    }
    FAQ_DATA.append(new_faq)
    return new_faq
