# src/benchmark.py
import time

def benchmark(docs, query):
    """
    Simple dummy benchmark comparing TF-IDF vs 'LLM'.
    Returns dict with similarity + fake output.
    """
    start = time.time()
    tfidf_scores = {i: len(query.split()) / (i+1) for i, _ in enumerate(docs)}
    tfidf_time = time.time() - start

    start = time.time()
    llm_output = f"[LLM simulated answer for query: '{query}']"
    llm_time = time.time() - start

    return {
        "tfidf_similarity": tfidf_scores,
        "tfidf_time": tfidf_time,
        "llm_output": llm_output,
        "llm_time": llm_time,
    }
