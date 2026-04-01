from flask_cors import CORS
from flask import Flask, jsonify, request
import feedparser

app = Flask(__name__)
CORS(app)


# Mapping of source to RSS feed URLs
RSS_FEEDS = {
    "ndtv": "https://feeds.feedburner.com/ndtvnews-top-stories",
    "toi": "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
    "hindu": "https://www.thehindu.com/news/national/feeder/default.rss"
}

@app.route("/")
def home():
    return jsonify({"message": "Backend is running!"})

@app.route("/api/news")
def get_news():
    source = request.args.get("source", "all").lower()

    articles = []

    sources_to_fetch = RSS_FEEDS.keys() if source == "all" else [source]

    for src in sources_to_fetch:
        if src not in RSS_FEEDS:
            continue  # skip invalid sources
        feed = feedparser.parse(RSS_FEEDS[src])
        for entry in feed.entries[:15]:  # limit to 15 articles per source
            articles.append({
                "title": entry.get("title", ""),
                "link": entry.get("link", ""),
                "description": entry.get("description", ""),
                "pubDate": entry.get("published", ""),
                "source": src,
                "category": entry.get("category", "general").lower() if "category" in entry else "general"
            })

    return jsonify({"articles": articles})

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)