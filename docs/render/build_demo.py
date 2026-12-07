"""Builds docs/render/demo.html from the real template and real model predictions."""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(root); sys.path.insert(0, root)
from process import sentiment_clf

clf = sentiment_clf()
history = ["my flight got cancelled and they lost my bag",
           "the new dining hall menu is honestly amazing",
           "ugh, midterms are going to destroy me",
           "i love this coffee shop so much"]
current = sys.argv[1] if len(sys.argv) > 1 else "just got my internship offer, best day ever"
out = sys.argv[2] if len(sys.argv) > 2 else "docs/render/demo.html"
calls = [[t, clf.process(t)] for t in history + [current]]
html = open("templates/index.html").read()
tail = html[html.index('<script src="https://code.jquery'):html.index("</body>")]
demo = (f'<script>{open("static/js/main.js").read()}\n'
        f'for (const [t,p] of {json.dumps(calls)}) renderResult(t,p);\n'
        f'document.getElementById("userInput").value = {json.dumps(current)};</script>\n')
open(out, "w").write(html.replace(tail, demo))
print(calls[-1][1]["label"], calls[-1][1]["confidence"])
