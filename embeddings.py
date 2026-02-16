import requests
import numpy as np
from config import *

def get_embeddings(texts):
    url = f"{AIPIPE_BASE_URL}/embeddings"

    headers = {
        "Authorization": f"Bearer {AIPIPE_TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "model": EMBEDDING_MODEL,
        "input": texts
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code != 200:
        raise Exception(response.text)

    result = response.json()
    return [np.array(item["embedding"]) for item in result["data"]]
