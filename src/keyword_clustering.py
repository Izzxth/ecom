# src/keyword_clustering.py
from sklearn.cluster import KMeans
import numpy as np

def cluster_keywords(keywords, n_clusters=2):
    """
    Fake clustering (embeddings skipped for speed).
    Just uses string lengths as features.
    """
    if not keywords:
        return {0: ["default"]}

    X = np.array([[len(k)] for k in keywords])
    kmeans = KMeans(n_clusters=min(n_clusters, len(keywords)), random_state=42, n_init=10)
    labels = kmeans.fit_predict(X)

    clusters = {}
    for word, label in zip(keywords, labels):
        clusters.setdefault(int(label), []).append(word)

    return clusters

# alias
get_clusters = cluster_keywords
