---

# **Spelling Corrector – Web App (Flask + Python + PyInstaller)**

A cross-platform **Spelling & Grammar Correction Tool** built using Python.
Runs as a **web app** in development.

---

#  **Features**

* ✔ Spell correction via **PySpellChecker**
* ✔ Grammar correction via **LanguageTool** (requires Java)
* ✔ Clean & simple web UI (HTML + Flask templates)
* ✔ Desktop `.app` for macOS using **PyInstaller**
* ✔ auto-opens browser on startup
* ✔ works fully offline (except grammar if Java missing)

---

# **Project Structure**

```
spelling-corrector/
│
├── app.py                     # Main Flask app
├── launcher.py                # Entry point for .app (opens browser + starts Flask)
├── logic.py                   # Spell + Grammar correction logic
├── grammar-corrector.py       # Optional grammar helper module
├── requirements.txt           # Python dependencies
│
├── templates/                 # HTML UI templates
│     └── index.html
│
├── venv/                      # Virtual environment (DO NOT bundle)
│
└── dist/                      # PyInstaller output (SpellingCorrector.app)
```

---

# ** Setup & Installation**

## Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## (Optional) Install Java for Grammar Checking

LanguageTool requires Java 11+:

Check:

```bash
java -version
```

If missing → install from:
[https://adoptium.net/](https://adoptium.net/)

---

# ** Run Web App in Development**

```bash
source venv/bin/activate
python3 app.py
```

When the server starts, visit:
 [http://127.0.0.1:5000](http://127.0.0.1:5000)

---



The app will:

* Start a local Flask server
* Automatically open your browser
* Load: [http://127.0.0.1:5000](http://127.0.0.1:5000) (or a custom port)

---

# ** Changing Default Port (macOS Recommended)**

Port **5000** is often used by AirPlay.

Modify `launcher.py`:

```python
PORT = int(os.environ.get("PORT", "5001"))
```

Run app on port 5001:

```bash
PORT=5001 open dist/SpellingCorrector.app
```

Browser will open:

[http://127.0.0.1:5001](http://127.0.0.1:5001)

---


# ** Troubleshooting**

### Port Already in Use

Message:

```
Address already in use
Port 5000 is in use by another program.
```

Check:

```bash
sudo lsof -nP -iTCP:5000 -sTCP:LISTEN
```

Kill:

```bash
sudo kill -9 <PID>
```

Or use custom port:

```bash
PORT=5001 open dist/SpellingCorrector.app
```

---

### SpellChecker error — “dictionary (en) does not exist”

Means PySpellChecker dictionary wasn’t bundled.

Fix: include spellchecker directory:

```bash
--add-data "/path/to/spellchecker:spellchecker"
```

---

### Grammar not working

Java missing. Install Java 11+ and restart app.

---

### Blank screen / UI not loading

Run executable manually:

```bash
./dist/SpellingCorrector.app/Contents/MacOS/SpellingCorrector
```

Look for:

* TemplateNotFound
* Module import errors
* Missing add-data paths



# ** Architecture Diagram (DOT Format)**

<img width="5506" height="632" alt="graphviz" src="https://github.com/user-attachments/assets/51862eff-644c-4b69-8ec9-9126c81d421f" />



Your application can now run as:

### ✔ A Flask Web App (development mode)

### ✔ A macOS Desktop Application (.app)

### ✔ Offline spell corrector

### ✔ Optional grammar checker (Java-powered)

---

# ** Final UI **

<img width="1236" height="768" alt="Screenshot 2025-11-17 at 12 55 49 PM" src="https://github.com/user-attachments/assets/030ec781-8481-43ba-a7df-e1a65da9c465" />

