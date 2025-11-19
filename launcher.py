# launcher.py
import threading
import webbrowser
import time
import os, sys

# point to project base (works when frozen)
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(os.path.dirname(__file__))

# Add base_path to PYTHONPATH so app imports logic, etc.
sys.path.insert(0, base_path)

# Import Flask app
from app import app  # your app.py must define `app` variable (Flask instance)

def open_browser_later(url, delay=1.2):
    time.sleep(delay)
    try:
        webbrowser.open(url)
    except Exception:
        pass

def run():
    # Launch Flask in a thread so we can open browser
    host = "127.0.0.1"
    port = 5000
    url = f"http://{host}:{port}/"

    # open browser slightly after server starts
    threading.Thread(target=open_browser_later, args=(url, 1.5), daemon=True).start()

    # IMPORTANT: set debug=False and use_reloader=False
    # so we don't spawn multiple processes in frozen mode
    app.run(host=host, port=port, debug=False, use_reloader=False)

if __name__ == "__main__":
    run()
