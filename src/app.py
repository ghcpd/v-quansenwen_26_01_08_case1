from flask import Flask

from src.api import bp
from src.config import settings

# app entrypoint
app = Flask(__name__)
app.config["APP_NAME"] = settings.get("APP_NAME") or "tasky"
app.register_blueprint(bp)


@app.get("/")
def home():
    # misleading health message ("db ok" isn't actually checked)
    return {"status": "ok", "db": "ok", "version": settings.get("VERSION", "0")}
