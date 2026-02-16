import requests
from config import *

def rerank(query, candidates, top_k=7):
    url = f"{AIPIPE_BASE_URL}/chat/completions"

    headers = {
        "Authorization": f"Bearer {AIPIPE_TOKEN}",
        "Content-Type": "application/json"
    }

    reranked = []

    for doc in candidates:
        prompt = f"""
Query: "{query}"

Document:
"{doc['content']}"

Rate relevance from 0 to 10.
Respond with only a number.
"""

        data = {
            "model": RERANK_MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(url, headers=headers, json=data)

        if response.status_code != 200:
            raise Exception(response.text)

        result = response.json()
        score = float(result["choices"][0]["message"]["content"].strip())

        doc["score"] = score / 10.0
        reranked.append(doc)

    reranked.sort(key=lambda x: x["score"], reverse=True)
    return reranked[:top_k]
