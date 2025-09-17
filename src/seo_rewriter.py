# src/seo_rewriter.py
def rewrite_description(text, keywords=None):
    """
    Dummy SEO rewriter — appends keywords to text.
    Safe fallback if transformers not available.
    """
    if not text:
        return "No description provided."
    if keywords:
        return f"{text} (Optimized with: {', '.join(keywords)})"
    return text + " (SEO optimized)"
