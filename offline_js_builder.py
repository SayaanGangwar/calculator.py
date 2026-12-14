"""Build the Stlite browser app in index.html."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def offline_js_calculator_html() -> str:
    """Return a Stlite page embedding the current calculator.py source."""
    calculator_source = (ROOT / "calculator.py").read_text(encoding="utf-8")
    source_json = json.dumps(calculator_source).replace("<", "\\u003c")
    template = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="application-name" content="OmniMath STEM Studio">
<meta name="description" content="Interactive mathematics and physics learning with step-by-step study tools and STEM visualizations.">
<title>OmniMath STEM Studio — Interactive Mathematics &amp; Physics Learning</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@0.90.0/build/stlite.css">
<style>
html, body, #root { margin: 0; min-height: 100%; }
body { background: #0B0F19; color: #F8FAFC; font-family: sans-serif; }
#loading { padding: 2rem; text-align: center; }
</style>
</head>
<body>
<div id="root"><p id="loading">Loading OmniMath. Internet access is needed to fetch Stlite and Python packages.</p></div>
<script type="module">
import { mount } from "https://cdn.jsdelivr.net/npm/@stlite/browser@0.90.0/build/stlite.js";
const calculatorSource = __OMNIMATH_SOURCE_JSON__;
mount({
  entrypoint: "calculator.py",
  files: { "calculator.py": calculatorSource },
  requirements: ["sympy", "numpy", "plotly", "pandas", "matplotlib", "pillow", "pytesseract"],
  streamlitConfig: {
    "theme.base": "dark",
    "theme.primaryColor": "#38BDF8",
    "theme.backgroundColor": "#0B0F19",
    "theme.secondaryBackgroundColor": "#131A2B",
    "theme.textColor": "#F8FAFC",
    "theme.font": "sans serif",
    "client.toolbarMode": "viewer"
  }
}, document.getElementById("root"));
</script>
</body>
</html>
"""
    return template.replace("__OMNIMATH_SOURCE_JSON__", source_json)


def build_index_html() -> Path:
    """Regenerate the browser app served from index.html."""
    output_path = ROOT / "index.html"
    output_path.write_text(offline_js_calculator_html(), encoding="utf-8")
    return output_path


if __name__ == "__main__":
    print(f"Generated {build_index_html()}")
