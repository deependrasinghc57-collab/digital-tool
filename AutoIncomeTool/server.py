from flask import Flask
import threading
import time
import auto_income

app = Flask(__name__)

@app.route('/')
def home():
    return "AutoIncomeTool is alive!"

def run_bot():
    while True:
        try:
            auto_income.main()
        except Exception as e:
            print("Error:", e)
        time.sleep(86400)  # run once every 24h

def keep_alive():
    t = threading.Thread(target=app.run, kwargs={"host": "0.0.0.0", "port": 8080})
    t.start()

if __name__ == "__main__":
    keep_alive()
    run_bot()
