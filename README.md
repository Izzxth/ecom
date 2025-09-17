🛒 AI-Powered E-Commerce Insights

**Prototype:** Competitor analysis, trend discovery, keyword clustering, and SEO optimization using AI.


## **Overview**

This project demonstrates an **end-to-end AI pipeline for e-commerce insights**. It helps product managers, marketers, and data teams to:

- Analyze competitor products
- Discover market trends from product descriptions
- Cluster relevant keywords for SEO and marketing
- Rewrite product descriptions in an SEO-friendly manner
- Benchmark traditional ML (TF-IDF) vs LLM-based approaches for product search queries

The interactive dashboard is built with **Streamlit** and powered by **NLP, embeddings, and transformer-based models**.

---

## **Features**

1. **Competitor Product Data**  
   - Load product listings from JSON
   - Display `product_id`, `title`, `description`, `price`, `brand`, and `category`  

2. **Trend Discovery (Topic Modeling)**  
   - Extract topics from product descriptions
   - Identify trends in products (e.g., “Wireless Audio”, “Gaming Accessories”)

3. **Keyword Clustering**  
   - Cluster keywords using embeddings
   - Identify groups of related terms for SEO optimization

4. **SEO-Friendly Product Description Rewriter**  
   - Rewrite descriptions to include target keywords naturally
   - Improves visibility in search and e-commerce listings

5. **Benchmark: Traditional ML vs LLM**  
   - Compare TF-IDF similarity vs LLM relevance for product queries
   - Demonstrates AI-powered search improvements

---

Install dependencies:
pip install -r requirements.txt

Run:
python -m streamlit run app.py

