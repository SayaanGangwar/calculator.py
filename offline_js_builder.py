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
<meta name="application-name" content="OmniMath">
<meta name="title" content="OmniMath">
<meta name="description" content="A focused workspace for solving, graphing, and practicing math.">
<meta name="google-site-verification" content="h3snhgwISajh6Eb1zvK3vrbl3v1Ywp-5Hhu7G4rY7DU">
<meta property="og:title" content="OmniMath">
<meta property="og:description" content="A focused workspace for solving, graphing, and practicing math.">
<meta property="og:type" content="website">
<meta property="og:image" content="/omnimath-logo.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="OmniMath">
<meta name="twitter:description" content="A focused workspace for solving, graphing, and practicing math.">
<meta name="twitter:image" content="/omnimath-logo.svg">
<title>OmniMath</title>
<link rel="icon" type="image/svg+xml" href="/omnimath-logo.svg">
<link rel="apple-touch-icon" href="/omnimath-logo.svg">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@0.90.0/build/stlite.css">
<style>
html, body, #root { margin: 0; min-height: 100%; }
body { background: #0B0F19; color: #F8FAFC; font-family: sans-serif; }
#loading { min-height: 100vh; display: grid; place-content: center; gap: 18px; padding: 2rem; text-align: center; }
#loading img { width: 160px; height: 160px; object-fit: contain; margin: 0 auto; filter: drop-shadow(0 14px 28px rgba(56, 189, 248, 0.24)); }
#loading strong { font-size: 28px; letter-spacing: 0; }
</style>
</head>
<body>
<div id="root"><div id="loading"><img src="/omnimath-logo.svg" alt="OmniMath"><strong>OmniMath</strong><span>Loading. Internet access is needed to fetch Python packages.</span></div></div>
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
