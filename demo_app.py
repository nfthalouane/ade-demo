# النسخة التجريبية على الإنترنت: تفك الكود من ade_code.zip ثم تشغله ببيانات وهمية
import hashlib, os, runpy, sys, tempfile, zipfile
from pathlib import Path
import streamlit as st

archive = Path(__file__).resolve().parent / "ade_code.zip"
target = Path(tempfile.gettempdir()) / ("ade_" + hashlib.sha256(archive.read_bytes()).hexdigest()[:12])
if not (target / "ready").exists():
    with zipfile.ZipFile(archive) as z:
        z.extractall(target)
    (target / "ready").touch()

os.environ["ADE_DEMO"] = "1"
if str(target) not in sys.path:
    sys.path.insert(0, str(target))
for key, value in {"theme.base": "light", "theme.primaryColor": "#12386b", "client.toolbarMode": "minimal"}.items():
    st._config.set_option(key, value)
runpy.run_path(str(target / "app.py"), run_name="__main__")
