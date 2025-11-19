# logic.py
# Core spelling + grammar correction logic.
# - Uses pyspellchecker for spelling correction
# - Optionally uses language_tool_python for grammar (requires Java)
# Exposes: correct_text(text, use_grammar=True) -> (corrected_text, debug_info)
#          get_status() -> dict

import re
import traceback

# Spell checker
from spellchecker import SpellChecker
spell = SpellChecker()

# Optional grammar tool import
try:
    import language_tool_python
    LT_IMPORTED = True
except Exception:
    language_tool_python = None
    LT_IMPORTED = False

def spell_correct_text(text):
    """
    Correct words in text while preserving punctuation and whitespace.
    Ensure no None values are appended.
    """
    tokens = re.findall(r"\w+|[^\w\s]|\s+", text, re.UNICODE)
    corrected = []

    for idx, tok in enumerate(tokens):
        # preserve whitespace
        if tok.isspace():
            corrected.append(tok)
            continue

        # only apply spelling correction to alphanumeric/underscore tokens
        if re.fullmatch(r"[A-Za-z0-9_]+", tok):
            lower = tok.lower()
            try:
                corr = spell.correction(lower)
            except Exception:
                corr = None

            if not corr:
                corr = lower

            # preserve capitalization
            if tok[0].isupper():
                corr = corr.capitalize()

            corrected.append(str(corr))
        else:
            # punctuation or mixed token
            corrected.append(tok)

    return "".join(corrected)

def apply_grammar(text):
    """
    Attempt to apply LanguageTool grammar corrections.
    Returns (corrected_text, debug_str).
    If LanguageTool is unavailable or fails, returns original text and debug info.
    """
    debug_lines = []
    if not LT_IMPORTED:
        debug_lines.append("language_tool_python not installed or failed to import.")
        return text, "\n".join(debug_lines)

    try:
        tool = language_tool_python.LanguageTool('en-US')
        matches = tool.check(text)
        corrected = language_tool_python.utils.correct(text, matches)
        debug_lines.append(f"LanguageTool applied. Matches found: {len(matches)}.")
        return corrected, "\n".join(debug_lines)
    except Exception as e:
        debug_lines.append("LanguageTool runtime error: " + str(e))
        debug_lines.append(traceback.format_exc())
        return text, "\n".join(debug_lines)

def correct_text(text, use_grammar=True):
    """
    Top-level function.
    Returns (final_text, debug_info)
    """
    if not text:
        return "", "No input text provided."

    # Step 1: Spelling
    spelled = spell_correct_text(text)
    debug = ["Spelling correction applied."]

    # Step 2: Grammar (optional)
    if use_grammar:
        corrected, gdebug = apply_grammar(spelled)
        debug.append(gdebug)
        return corrected, "\n".join(debug)
    else:
        debug.append("Grammar not requested.")
        return spelled, "\n".join(debug)

def get_status():
    """
    Returns status dict to help the UI show whether grammar is available.
    """
    status = {
        "pyspellchecker_installed": True,
        "language_tool_imported": LT_IMPORTED
    }
    if LT_IMPORTED:
        # try to instantiate LanguageTool to check Java availability
        try:
            _ = language_tool_python.LanguageTool('en-US')
            status["language_tool_java_ok"] = True
        except Exception as e:
            status["language_tool_java_ok"] = False
            status["language_tool_error"] = str(e)
    return status
