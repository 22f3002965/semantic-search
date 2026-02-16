import json
import random

topics = [
    "climate change", "global economy", "technology innovation",
    "artificial intelligence", "space exploration", "healthcare reform",
    "cybersecurity", "education policy", "renewable energy",
    "stock markets", "international relations", "sports championships",
    "natural disasters", "public transportation", "urban development",
    "inflation rates", "startup ecosystem", "digital privacy",
    "blockchain adoption", "climate policies"
]

documents = []

for i in range(114):
    topic = random.choice(topics)

    documents.append({
        "id": i,
        "content": f"Breaking news report about {topic}. This article discusses recent developments in {topic}, including expert opinions, statistics, and future outlook. The story highlights the impact of {topic} on society, economy, and global affairs.",
        "metadata": {
            "source": f"news_article_{i}.txt",
            "category": topic
        }
    })

with open("data/news.json", "w") as f:
    json.dump(documents, f, indent=2)

print(f"Generated {len(documents)} news documents.")
