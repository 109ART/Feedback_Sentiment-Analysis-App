from flask import Flask, render_template, request

app = Flask(__name__)

# Simple rule-based sentiment dictionary (Lexicon approach without ML)
POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "awesome", "fantastic", 
    "love", "best", "happy", "wonderful", "nice", "helpful", "superb"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "horrible", "awful", "worst", "poor", 
    "hate", "disappointing", "useless", "sad", "slow", "broken", "angry"
}

def analyze_sentiment(text, rating):
    """
    Analyzes sentiment based on keywords and user-selected star rating 
    without using any machine learning models.
    """
    # Convert text to lowercase for case-insensitive matching
    words = text.lower().split()
    
    pos_count = sum(1 for word in words if word in POSITIVE_WORDS)
    neg_count = sum(1 for word in words if word in NEGATIVE_WORDS)
    
    # Factor in the user star rating only if a valid rating is provided
    if rating:
        try:
            rating = int(rating)
            if rating >= 4:
                pos_count += 2
            elif rating > 0 and rating <= 2:
                neg_count += 2
        except ValueError:
            pass # Ignore if rating is not a valid integer

    # Determine final sentiment label
    if pos_count > neg_count:
        return "Positive", "success"
    elif neg_count > pos_count:
        return "Negative", "danger"
    else:
        return "Neutral", "warning"

@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = None
    badge_class = None
    user_review = ""
    user_rating = ""  # No hardcoded default bias

    if request.method == "POST":
        user_review = request.form.get("review", "")
        user_rating = request.form.get("rating", "") # Capture user selected star rating
        
        # Get sentiment result and styling class
        sentiment, badge_class = analyze_sentiment(user_review, user_rating)

    return render_template(
        "index.html", 
        sentiment=sentiment, 
        badge_class=badge_class, 
        user_review=user_review,
        user_rating=user_rating
    )

if __name__ == "__main__":
    app.run(debug=True)