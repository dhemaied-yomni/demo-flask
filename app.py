import os
import platform
import socket
from datetime import datetime

from flask import Flask

app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>App Flask - PaaS privé</title>
  <style>
    body {{ margin: 0; min-height: 100vh; display: grid; place-items: center;
           font-family: "Segoe UI", system-ui, sans-serif; color: #fff;
           background: linear-gradient(135deg, #0b7285, #0f1420); }}
    .card {{ text-align: center; padding: 48px 56px; border-radius: 20px;
            background: rgba(255,255,255,.08); }}
    h1 {{ margin: 0 0 12px; font-size: 2.2rem; }}
    p {{ margin: 6px 0; opacity: .9; }}
    .tag {{ display: inline-block; margin-top: 18px; padding: 6px 14px;
           border-radius: 999px; background: #e8590c; font-weight: 600; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>🐍 Application Flask en ligne</h1>
    <p>Déployée automatiquement par mon PaaS privé – Projet GLSI</p>
    <p>Machine : <b>{host}</b> · Python {py}</p>
    <p>Heure du serveur : {now}</p>
    <span class="tag">Flask · Gunicorn · Nginx · systemd</span>
  </div>
</body>
</html>"""


@app.get("/")
def home():
    return PAGE.format(
        host=socket.gethostname(),
        py=platform.python_version(),
        now=datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    )


@app.get("/health")
def health():
    return {"status": "ok", "host": socket.gethostname()}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
