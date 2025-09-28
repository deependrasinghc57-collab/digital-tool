import os
import requests
from datetime import datetime

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
WP_SITE_URL = os.getenv('WP_SITE_URL')
WP_USERNAME = os.getenv('WP_USERNAME')
WP_APP_PASSWORD = os.getenv('WP_APP_PASSWORD')
TOPIC_SEED = os.getenv('TOPIC_SEED', 'money tips, student hacks, tech news').split(',')

if not (OPENAI_API_KEY and WP_SITE_URL and WP_USERNAME and WP_APP_PASSWORD):
    raise SystemExit('Set required environment variables!')

def generate_article(topic):
    prompt = f"Write a 600-word SEO blog post about {topic}. Include a catchy title and clear subheadings." 
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
    data = {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": prompt}], "max_tokens": 800}
    r = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=data, timeout=30)
    r.raise_for_status()
    return r.json()['choices'][0]['message']['content']

def post_to_wordpress(title, body):
    url = WP_SITE_URL.rstrip('/') + '/wp-json/wp/v2/posts'
    auth = (WP_USERNAME, WP_APP_PASSWORD)
    payload = {"title": title, "content": body, "status": "publish"}
    r = requests.post(url, auth=auth, json=payload, timeout=30)
    r.raise_for_status()
    return r.json()

def main():
    topic = TOPIC_SEED[int(datetime.utcnow().timestamp()) % len(TOPIC_SEED)]
    text = generate_article(topic)
    lines = [l for l in text.split('\n') if l.strip()]
    title = lines[0]
    body = '\n'.join(lines[1:])
    post = post_to_wordpress(title, body)
    print("Published:", post.get('link'))

if __name__ == "__main__":
    main()
