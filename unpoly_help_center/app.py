from flask import Flask, render_template, request

app = Flask(__name__)

CATEGORIES = {
    "getting-started": {
        "name": "Getting Started",
        "icon": "🚀"
    },
    "account": {
        "name": "Account & Billing",
        "icon": "👤"
    },
    "technical": {
        "name": "Technical Support",
        "icon": "🔧"
    },
    "features": {
        "name": "Features",
        "icon": "✨"
    }
}

FAQ_DATA = [
    {
        "id": 1,
        "category": "getting-started",
        "question": "How do I create an account?",
        "answer": "Creating an account is simple! Click the 'Sign Up' button in the top right corner, enter your email address and create a password. You'll receive a confirmation email to verify your account.",
        "related": [2, 5],
        "tags": ["account", "signup", "registration"]
    },
    {
        "id": 2,
        "category": "getting-started",
        "question": "What are the system requirements?",
        "answer": "Our platform works on any modern web browser including Chrome, Firefox, Safari, and Edge. For mobile devices, we support iOS 12+ and Android 8+. You'll need a stable internet connection for the best experience.",
        "related": [1, 8],
        "tags": ["technical", "requirements", "browser"]
    },
    {
        "id": 3,
        "category": "getting-started",
        "question": "Is there a mobile app available?",
        "answer": "Yes! We have mobile apps available for both iOS and Android. You can download them from the App Store or Google Play Store. The mobile apps offer most of the features available on the web version.",
        "related": [2],
        "tags": ["mobile", "app", "download"]
    },
    {
        "id": 4,
        "category": "account",
        "question": "How do I reset my password?",
        "answer": "If you've forgotten your password, click the 'Forgot Password' link on the login page. Enter your email address and we'll send you instructions to reset your password. The reset link is valid for 24 hours.",
        "related": [5, 6],
        "tags": ["password", "security", "login"]
    },
    {
        "id": 5,
        "category": "account",
        "question": "Can I change my email address?",
        "answer": "Yes, you can update your email address from your account settings. Go to Settings > Profile > Email. You'll need to verify your new email address before the change takes effect.",
        "related": [4, 7],
        "tags": ["email", "settings", "profile"]
    },
    {
        "id": 6,
        "category": "account",
        "question": "How do I cancel my subscription?",
        "answer": "To cancel your subscription, go to Settings > Billing > Manage Subscription. Click 'Cancel Subscription' and follow the prompts. Your access will continue until the end of your current billing period.",
        "related": [7, 10],
        "tags": ["billing", "cancel", "subscription"]
    },
    {
        "id": 7,
        "category": "account",
        "question": "What payment methods do you accept?",
        "answer": "We accept all major credit cards (Visa, MasterCard, American Express), PayPal, and Apple Pay. For enterprise customers, we also offer invoice billing with NET 30 terms.",
        "related": [6, 10],
        "tags": ["payment", "billing", "credit card"]
    },
    {
        "id": 8,
        "category": "technical",
        "question": "Why is the site loading slowly?",
        "answer": "Slow loading can be caused by several factors: slow internet connection, browser cache issues, or server maintenance. Try clearing your browser cache, checking your internet speed, or try again in a few minutes.",
        "related": [2, 9],
        "tags": ["performance", "speed", "troubleshooting"]
    },
    {
        "id": 9,
        "category": "technical",
        "question": "I'm getting an error message. What should I do?",
        "answer": "First, try refreshing the page. If the error persists, clear your browser cache and cookies, then try again. If you're still experiencing issues, contact our support team with the error message details.",
        "related": [8, 12],
        "tags": ["error", "troubleshooting", "support"]
    },
    {
        "id": 10,
        "category": "account",
        "question": "Do you offer refunds?",
        "answer": "Yes, we offer a 30-day money-back guarantee for all new subscriptions. If you're not satisfied, contact our support team within 30 days of your purchase for a full refund.",
        "related": [6, 7],
        "tags": ["refund", "money-back", "billing"]
    },
    {
        "id": 11,
        "category": "features",
        "question": "How do I export my data?",
        "answer": "You can export your data from Settings > Data & Privacy > Export Data. Choose the format (CSV or JSON) and click 'Export'. You'll receive an email when your export is ready to download.",
        "related": [12],
        "tags": ["export", "data", "download"]
    },
    {
        "id": 12,
        "category": "features",
        "question": "Can I integrate with other apps?",
        "answer": "Yes! We offer integrations with popular tools like Slack, Google Drive, Dropbox, and more. Go to Settings > Integrations to browse and connect your favorite apps.",
        "related": [11],
        "tags": ["integrations", "api", "apps"]
    },
    {
        "id": 13,
        "category": "features",
        "question": "Is there a limit on storage?",
        "answer": "Storage limits depend on your plan. Free accounts get 5GB, Pro accounts get 100GB, and Enterprise accounts get unlimited storage. You can check your current usage in Settings > Storage.",
        "related": [14],
        "tags": ["storage", "limits", "plans"]
    },
    {
        "id": 14,
        "category": "features",
        "question": "How do I share files with others?",
        "answer": "To share files, click the 'Share' button on any file or folder. You can invite people by email or generate a shareable link. You can also set permissions (view only, edit, or admin).",
        "related": [13],
        "tags": ["sharing", "collaboration", "files"]
    }
]

@app.route('/')
def index():
    return render_template('index.html', categories=CATEGORIES)

@app.route('/category/<category_id>')
def category(category_id):
    if category_id not in CATEGORIES:
        return "Category not found", 404
    
    category_faqs = [faq for faq in FAQ_DATA if faq['category'] == category_id]
    
    return render_template(
        'category.html',
        category=CATEGORIES[category_id],
        faqs=category_faqs,
        all_faqs=FAQ_DATA
    )

@app.route('/faq/<int:faq_id>')
def faq_detail(faq_id):
    faq = next((f for f in FAQ_DATA if f['id'] == faq_id), None)
    
    if not faq:
        return "FAQ not found", 404
    
    related_faqs = [f for f in FAQ_DATA if f['id'] in faq['related']]
    
    return render_template(
        'faq_detail.html',
        faq=faq,
        related_faqs=related_faqs,
        category=CATEGORIES[faq['category']]
    )

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    
    if not query:
        return render_template('search_results.html', results=[], query='')
    
    results = []
    for faq in FAQ_DATA:
        if (query in faq['question'].lower() or 
            query in faq['answer'].lower() or
            any(query in tag for tag in faq['tags'])):
            results.append(faq)
    
    return render_template('search_results.html', results=results, query=query)

@app.route('/feedback/<int:faq_id>', methods=['POST'])
def feedback(faq_id):
    helpful = request.form.get('helpful')
    
    if helpful == 'yes':
        return '<div class="feedback-success">✓ Thanks for your feedback!</div>'
    else:
        return '<div class="feedback-success">Thanks! We\'ll work on improving this answer.</div>'

if __name__ == '__main__':
    app.run(debug=True, port=5003)