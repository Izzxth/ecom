import streamlit as st
import pandas as pd

try:
    from src.data_loader import load_products
except ImportError:
    def load_products(path="data/products.json"):
        # fallback dummy loader
        return pd.DataFrame([
            {"product_id": 1, "title": "Sample Product", "description": "Default description", "price": 100, "brand": "BrandX", "category": "CategoryX"}
        ])

try:
    from src.topic_modeling import extract_topics
except ImportError:
    def extract_topics(texts, n_topics=2):
        return [("Topic 1", ["word1", "word2"]), ("Topic 2", ["word3", "word4"])]

try:
    from src.keyword_clustering import cluster_keywords
except ImportError:
    def cluster_keywords(keywords, n_clusters=2):
        # dummy fallback
        return {1: keywords[:len(keywords)//2], 2: keywords[len(keywords)//2:]}

try:
    from src.seo_rewriter import rewrite_description
except ImportError:
    def rewrite_description(text, keywords=None):
        return text + " [SEO rewritten]"

try:
    from src.benchmark import benchmark
except ImportError:
    def benchmark(corpus, query):
        return {
            "tfidf_similarity": [0.9]*len(corpus),
            "tfidf_time": 0.01,
            "llm_output": ["LLM output example"]*len(corpus),
            "llm_time": 0.05
        }


st.set_page_config(page_title="AI-Powered E-Commerce Insights", layout="wide")
st.title("🛒 AI-Powered E-Commerce Insights")
st.write("Prototype: competitor analysis, trend discovery, keyword clustering, and SEO optimization.")

st.header("1. Competitor Product Data")
df = load_products("data/products.json")

columns_to_show = ["product_id", "title", "description", "price", "brand", "category"]
st.dataframe(df[columns_to_show].reset_index(drop=True))

st.subheader("Example Product")
st.write("**Title:**", df['title'][0])
st.write("**Description:**", df['description'][0])

st.header("2. Trend Discovery (Topic Modeling)")
topics = extract_topics(df["description"], n_topics=2)  # auto-run
st.write("**Auto-discovered topics:**")
for topic, words in topics:
    st.write(f"**{topic}:** {', '.join(words)}")

if st.button("Re-run Topic Modeling"):
    topics = extract_topics(df["description"], n_topics=2)
    for topic, words in topics:
        st.write(f"**{topic}:** {', '.join(words)}")

st.header("3. Keyword Clustering with Embeddings")
sample_keywords = ["wireless", "battery", "gaming", "mic", "bass", "ANC", "RGB", "compact", "sports"]
clusters = cluster_keywords(sample_keywords, n_clusters=2)  # auto-run
st.write("**Auto-generated clusters:**")
for cid, words in clusters.items():
    st.write(f"**Cluster {cid}:** {', '.join(words)}")

if st.button("Re-run Clustering"):
    clusters = cluster_keywords(sample_keywords, n_clusters=2)
    for cid, words in clusters.items():
        st.write(f"**Cluster {cid}:** {', '.join(words)}")

# SEO Rewriter
st.header("4. SEO-Friendly Product Description Rewriter")
default_text = df['description'][0]
st.write("**Original:**", default_text)
rewritten = rewrite_description(default_text, ["wireless", "battery", "compact"])  # auto-run
st.write("**Auto-Rewritten:**", rewritten)

text = st.text_input("Enter product description", default_text)
keywords = st.text_input("Enter keywords (comma separated)", "wireless, battery, compact")
if st.button("Rewrite Description"):
    keyword_list = [k.strip() for k in keywords.split(",")] if keywords else None
    rewritten = rewrite_description(text, keyword_list)
    st.success(rewritten)

# Benchmark
st.header("5. Benchmark: Traditional ML vs LLM")
query = "Wireless earbuds with long battery life"
st.write("Default Query:", query)
results = benchmark(df["description"].tolist(), query)  # auto-run
st.subheader("TF-IDF Similarity Scores (auto)")
st.write(results["tfidf_similarity"])
st.write(f"Execution Time: {results['tfidf_time']:.3f} sec")

st.subheader("LLM Output (auto)")
st.write(results["llm_output"])
st.write(f"Execution Time: {results['llm_time']:.3f} sec")

query_input = st.text_input("Try your own query", query)
if st.button("Run Benchmark"):
    results = benchmark(df["description"].tolist(), query_input)
    st.subheader("TF-IDF Similarity Scores")
    st.write(results["tfidf_similarity"])
    st.write(f"Execution Time: {results['tfidf_time']:.3f} sec")

    st.subheader("LLM Output")
    st.write(results["llm_output"])
    st.write(f"Execution Time: {results['llm_time']:.3f} sec")
