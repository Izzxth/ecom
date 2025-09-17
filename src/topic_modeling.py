# src/topic_modeling.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import NMF
import pandas as pd

def extract_topics(docs, n_topics=2, n_top_words=5):
    """
    Extract simple topics using NMF (fallback-safe).
    Returns list of (Topic name, [top words]).
    """
    if isinstance(docs, pd.Series):
        docs = docs.dropna().tolist()

    if not docs:
        return [("Topic 1", ["default", "keywords"])]

    # TF-IDF
    vectorizer = TfidfVectorizer(stop_words="english", max_features=1000)
    X = vectorizer.fit_transform(docs)

    # NMF for topics
    nmf = NMF(n_components=n_topics, random_state=42)
    nmf.fit(X)

    words = vectorizer.get_feature_names_out()
    topics = []
    for idx, topic in enumerate(nmf.components_):
        top_words = [words[i] for i in topic.argsort()[:-n_top_words - 1:-1]]
        topics.append((f"Topic {idx+1}", top_words))

    return topics

# alias for safety
get_topics = extract_topics
