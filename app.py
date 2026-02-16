from flask import Flask, request, jsonify
import json
import time
from search import SemanticSearch
from flask_cors import CORS
from reranker import rerank

app = Flask(__name__)
CORS(app)

# Load documents
with open("data/news.json") as f:
    documents = json.load(f)

search_engine = SemanticSearch(documents)

@app.route("/search", methods=["POST"])
def search():
    start = time.time()
    
    data = request.json
    query = data["query"]
    k = data.get("k", 12)
    rerank_flag = data.get("rerank", True)
    rerankK = data.get("rerankK", 7)
    
    candidates = search_engine.search(query, k)
    
    if rerank_flag:
        results = rerank(query, candidates, rerankK)
    else:
        results = candidates[:rerankK]
    
    latency = int((time.time() - start) * 1000)
    
    return jsonify({
        "results": results,
        "reranked": rerank_flag,
        "metrics": {
            "latency": latency,
            "totalDocs": len(documents)
        }
    })

if __name__ == "__main__":
    app.run(port=5000)
