import json, os
BASE = os.path.join(os.path.dirname(__file__), "..", "..", "data")
CLINIC_FILE = os.path.join(BASE, "clinic_info.json")

def load_faqs():
    with open(CLINIC_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def query_faq(question: str, top_k: int = 3):
    """Very simple keyword-based retrieval: count overlap of tokens"""
    faqs = load_faqs()
    q = question.lower()
    scores = []
    for item in faqs:
        text = (item.get('question','') + ' ' + item.get('answer','')).lower()
        overlap = sum(1 for w in q.split() if w in text)
        scores.append((overlap, item))
    scores.sort(reverse=True, key=lambda x:x[0])
    results = [s[1]['answer'] for s in scores if s[0] > 0][:top_k]
    if not results:
        # fallback to top 3
        results = [item['answer'] for item in faqs[:top_k]]
    return results
