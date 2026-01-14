from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="unitary/toxic-bert",
    top_k=None,           # replaces return_all_scores
    truncation=True,      # VERY IMPORTANT
    max_length=512        # enforce model limit
)

def predict(text):
    """
    Returns:
    - predicted_label (str)
    - confidence (float)
    """
    scores = classifier(text)[0]
    top = max(scores, key=lambda x: x["score"])
    return top["label"], top["score"]
