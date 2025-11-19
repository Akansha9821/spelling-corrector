# app.py
# Flask web app that uses logic.py for correction.

from flask import Flask, request, render_template, send_file, redirect, url_for, jsonify
import io
import logic
# app.py (top)
import os, sys

if getattr(sys, 'frozen', False):
    # PyInstaller will unpack files into _MEIPASS
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(os.path.dirname(__file__))

template_folder = os.path.join(base_path, 'templates')

app = Flask(__name__, template_folder=template_folder)

# We'll keep the last corrected text in config for the simple download endpoint
app.config['LAST_CORRECTED'] = ""

@app.route("/", methods=["GET"])
def index():
    example = ("The balence sheet of a compny is very importent becaus it shows the finncial possition at a particuler time.\n"
               "Many new lerners gets confussed while preparing it, since they dont no which item should be added in assets and which goes to liabilites.\n"
               "Somtimes people even misundertand the diffrence between captial and income, leading to wrong calculashuns.\n"
               "If the acountant dont chek the entris properly, the hole statment can become unrelliable.\n"
               "Therfore, it is nessesary to follw the proper rules and maintane accurcy while making a balence sheet for any buisness organisashun.")
    status = logic.get_status()
    return render_template("index.html", example_text=example, status=status, corrected=None, debug="")

@app.route("/correct", methods=["POST"])
def correct():
    input_text = request.form.get("input_text", "")
    # Checkbox may send 'on', 'true', or be absent
    use_grammar_raw = request.form.get("use_grammar", "")
    use_grammar = use_grammar_raw.lower() in ("on", "true", "1")
    corrected, debug = logic.correct_text(input_text, use_grammar=use_grammar)
    app.config['LAST_CORRECTED'] = corrected
    status = logic.get_status()
    return render_template("index.html", example_text=input_text, status=status, corrected=corrected, debug=debug)

@app.route("/download", methods=["GET"])
def download():
    content = app.config.get('LAST_CORRECTED', "")
    if not content:
        return "No corrected content to download. Please correct text first.", 400
    buf = io.BytesIO()
    buf.write(content.encode("utf-8"))
    buf.seek(0)
    return send_file(buf, as_attachment=True, download_name="corrected_text.txt", mimetype="text/plain")

# JSON API for programmatic use
@app.route("/api/correct", methods=["POST"])
def api_correct():
    data = request.get_json(force=True, silent=True)
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' in JSON body"}), 400
    text = data.get('text', '')
    use_grammar = bool(data.get('use_grammar', True))
    corrected, debug = logic.correct_text(text, use_grammar=use_grammar)
    return jsonify({"corrected": corrected, "debug": debug})

@app.route("/status", methods=["GET"])
def status():
    return jsonify(logic.get_status())

if __name__ == "__main__":
    # Use host=0.0.0.0 if you want to access from other machines on the network
    app.run(host="127.0.0.1", port=5001, debug=True)
