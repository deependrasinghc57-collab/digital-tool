# AutoIncomeTool

Automates daily blog posting to WordPress. Ready for monetization via Google AdSense or affiliates.

## Setup Options

### Option 1: GitHub Actions (Fully Automatic)
1. Create GitHub repo and push all files.
2. Add Secrets in repo settings:
   - OPENAI_API_KEY
   - WP_SITE_URL
   - WP_USERNAME
   - WP_APP_PASSWORD
   - TOPIC_SEED (optional)
3. GitHub will auto-post daily.

### Option 2: Replit (Manual / Paid Always On)
1. Create new Python project on [Replit](https://replit.com).
2. Upload all files.
3. Add secrets via Replit’s lock icon.
4. Run manually or upgrade for scheduler.

### Option 3: Replit + Flask + UptimeRobot (Free 24/7)
1. Upload all files to Replit.
2. Run `server.py` → copy Replit web URL.
3. On [UptimeRobot](https://uptimerobot.com), set up a free HTTP monitor to ping your Replit URL every 5 minutes.
4. Bot stays alive + posts daily.

---
## Quick Install
```bash
pip install -r requirements.txt
python auto_income.py
```
