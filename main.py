# -*- coding: utf-8 -*-
from __future__ import annotations

import asyncio
import importlib.util
import os
import logging
import contextlib
import subprocess
import sys
import threading
import time
import urllib.request
import uuid
import webbrowser
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Any

from flask import Flask, jsonify, request, send_file, render_template_string

BASE = Path(__file__).resolve().parent
VOICE_DIR = BASE / "voices"
OUTPUT_DIR = BASE / "outputs"
# Tüm model ağırlıkları ve model önbellekleri proje içindeki voices altında tutulur.
PIPER_DIR = VOICE_DIR / "Piper"
CACHE_DIR = VOICE_DIR / "Cache"
HF_CACHE_DIR = CACHE_DIR / "HuggingFace"
TORCH_CACHE_DIR = CACHE_DIR / "Torch"
LOG_DIR = BASE / "logs"
for _directory in (VOICE_DIR, OUTPUT_DIR, PIPER_DIR, CACHE_DIR, HF_CACHE_DIR, TORCH_CACHE_DIR, LOG_DIR):
    _directory.mkdir(parents=True, exist_ok=True)
# Bu değişkenler model kütüphaneleri içe aktarılmadan önce ayarlanmalıdır.
os.environ["HF_HOME"] = str(HF_CACHE_DIR)
os.environ["HF_HUB_CACHE"] = str(HF_CACHE_DIR / "hub")
os.environ["HUGGINGFACE_HUB_CACHE"] = str(HF_CACHE_DIR / "hub")
os.environ["TRANSFORMERS_CACHE"] = str(HF_CACHE_DIR / "hub")
os.environ["TORCH_HOME"] = str(TORCH_CACHE_DIR)
os.environ["XDG_CACHE_HOME"] = str(CACHE_DIR)

app = Flask(__name__)
# Konsolda yalnızca önemli olaylar görünür; ayrıntılı hata kaydı dönen log dosyasına yazılır.
_logger = logging.getLogger("tts_reader")
_logger.setLevel(logging.INFO)
_file_handler = RotatingFileHandler(LOG_DIR / "app.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
_file_handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
_logger.addHandler(_file_handler)
class _QuietInstallPolling(logging.Filter):
    def filter(self, record):
        msg = record.getMessage()
        return not ("GET /api/install/" in msg)
logging.getLogger("werkzeug").addFilter(_QuietInstallPolling())
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)
_LOCK = threading.Lock()
_TASK_LOCK = threading.Lock()
_TASKS: dict[str, dict[str, Any]] = {}
_EMA = None
_YAZGI = None

PIPER_MODELS = {
    "piper-dfki": {
        "name": "DFKI", "file": "tr_TR-dfki-medium.onnx",
        "base": "https://huggingface.co/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium/",
        "license": "CC BY-NC-SA 4.0 (eğitim verisi; model kartını inceleyin)",
    },
    "piper-fahrettin": {
        "name": "Fahrettin", "file": "tr_TR-fahrettin-medium.onnx",
        "base": "https://huggingface.co/Derur/piper-tts-models/resolve/main/tr/fahrettin/",
        "license": "Model kartındaki lisans koşullarını kontrol edin",
    },
    "piper-fettah": {
        "name": "Fettah", "file": "tr_TR-fettah-medium.onnx",
        "base": "https://huggingface.co/Derur/piper-tts-models/resolve/main/tr/fettah/",
        "license": "Model kartındaki lisans koşullarını kontrol edin",
    },
}

VOICE_CATALOG = [
    {"id":"edge-emel","name":"Emel","engine":"Microsoft Edge Neural","engine_id":"edge","voice":"tr-TR-EmelNeural","install":"none","license":"Microsoft hizmet koşulları"},
    {"id":"edge-ahmet","name":"Ahmet","engine":"Microsoft Edge Neural","engine_id":"edge","voice":"tr-TR-AhmetNeural","install":"none","license":"Microsoft hizmet koşulları"},
    {"id":"ema-default","name":"EMA Lightning","engine":"EMA Lightning","engine_id":"ema","install":"ema","license":"Apache-2.0","size":"Paket küçük; PyTorch CPU bağımlılıkları ayrıca indirilir"},
    *[{"id":f"yazgi-{v}","name":f"Yazgı · {v}","engine":"Yazgı TTS","engine_id":"yazgi","voice":v,"install":"yazgi","license":"Apache-2.0","size":"Model ağırlıkları yaklaşık 616 MB"} for v in
      ["male-01","female-01","male-02","female-02","male-03","female-03","male-04","female-04"]],
    *[{"id":k,"name":v["name"],"engine":"Piper TTS","engine_id":"piper","install":"piper","model":k,"license":v["license"],"size":"Model yaklaşık 63 MB"} for k,v in PIPER_MODELS.items()],
    {"id":"enpe","name":"Enpe AI TTS","engine":"Enpe AI TTS","engine_id":"unavailable","install":"none","license":"Model kartına göre değişir","note":"Tarayıcı ONNX adaptörü henüz bu uygulamaya eklenmedi."},
    {"id":"zerre","name":"Zerre TTS","engine":"Zerre TTS","engine_id":"unavailable","install":"none","license":"Model kartına göre değişir","note":"Tarayıcı ONNX adaptörü henüz bu uygulamaya eklenmedi."},
    {"id":"okur","name":"Okur TTS","engine":"Okur TTS","engine_id":"unavailable","install":"none","license":"Model kartına göre değişir","note":"Üretim adaptörü henüz eklenmedi."},
    {"id":"ahenk","name":"Ahenk Cep","engine":"Ahenk Cep","engine_id":"unavailable","install":"none","license":"CC-BY-4.0","note":"Üretim adaptörü henüz eklenmedi."},
    {"id":"antalia","name":"Antalia Mini","engine":"Antalia Mini","engine_id":"unavailable","install":"none","license":"Model kartına göre değişir","note":"Üretim adaptörü henüz eklenmedi."},
    {"id":"freya","name":"FreyaTTS-small","engine":"Freya TTS","engine_id":"unavailable","install":"none","license":"Apache-2.0","note":"Üretim adaptörü henüz eklenmedi."},
    {"id":"mms","name":"Meta MMS Turkish","engine":"Meta MMS","engine_id":"unavailable","install":"none","license":"CC-BY-NC-4.0","note":"Üretim adaptörü henüz eklenmedi; ticari kullanım için uygun değildir."},
    {"id":"xtts","name":"XTTS-v2 (referans ses)","engine":"Coqui XTTS","engine_id":"unavailable","install":"none","license":"Coqui Public Model License","note":"Üretim adaptörü henüz eklenmedi."},
]

def module_available(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False

def piper_files_exist(voice_id: str) -> bool:
    model = PIPER_MODELS[voice_id]["file"]
    folder = PIPER_DIR / voice_id
    return (folder / model).is_file() and (folder / (model + ".json")).is_file()

def get_status():
    data = []
    for item in VOICE_CATALOG:
        row = dict(item)
        engine = row["engine_id"]
        if engine == "edge":
            row["status"] = "available"
            row["status_text"] = "İnternet bağlantısı gerekli"
        elif engine == "ema":
            row["status"] = "installed" if module_available("ema_lightning") else "not_installed"
            row["status_text"] = "Paket kurulu · ses testi yapılabilir" if row["status"] == "installed" else "Kurulabilir"
        elif engine == "yazgi":
            row["status"] = "installed" if module_available("yazgi_tts") else "not_installed"
            row["status_text"] = "Paket kurulu · ses testi yapılabilir" if row["status"] == "installed" else "Kurulabilir"
        elif engine == "piper":
            installed = module_available("piper")
            files = piper_files_exist(row["id"])
            row["status"] = "installed" if installed and files else ("package_only" if installed else "not_installed")
            row["status_text"] = "Model ve paket hazır" if installed and files else ("Paket kurulu · model eksik" if installed else "Kurulabilir")
        else:
            row["status"] = "unavailable"
            row["status_text"] = "Entegrasyon yok"
        row["can_install"] = row["install"] != "none"
        data.append(row)
    return data

def directory_size(path: Path) -> int:
    total = 0
    if not path.exists():
        return 0
    for item in path.rglob("*"):
        try:
            if item.is_file() and not item.is_symlink():
                total += item.stat().st_size
        except OSError:
            continue
    return total

def format_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} TB"

def storage_report():
    # Bütün model/ağırlık dosyaları ve motor önbellekleri voices altında tutulur.
    entries = [
        ("Piper ses modelleri", PIPER_DIR, "Ses modeli dosyaları"),
        ("Ortak Hugging Face model önbelleği", HF_CACHE_DIR, "Yazgı/EMA tarafından kullanılan model ağırlıkları"),
        ("PyTorch önbelleği", TORCH_CACHE_DIR, "PyTorch model ve önbellek dosyaları"),
    ]
    items = []
    for name, path, note in entries:
        size = directory_size(path)
        items.append({"name": name, "path": str(path), "bytes": size,
                      "size": format_size(size), "note": note})
    total = sum(x["bytes"] for x in items)
    return {
        "root": str(VOICE_DIR), "items": items,
        "total_bytes": total, "total": format_size(total),
        "outputs": str(OUTPUT_DIR), "python_packages": str(BASE / ".venv" / "Lib" / "site-packages"),
        "logs": str(LOG_DIR),
        "edge_note": "Edge Emel/Ahmet çevrim içi hizmettir; indirilen yerel model dosyası bulunmaz."
    }

def update_task(task_id: str, **values):
    with _TASK_LOCK:
        if task_id in _TASKS:
            _TASKS[task_id].update(values)
            _TASKS[task_id]["updated"] = time.time()

def run_pip(task_id: str, args: list[str]):
    update_task(task_id, message="Python paketi kuruluyor...", progress=5)
    cmd = [sys.executable, "-m", "pip", "install", *args]
    proc = subprocess.run(cmd, cwd=str(BASE), capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode:
        detail = (proc.stderr or proc.stdout or "pip kurulumu başarısız.")[-5000:]
        raise RuntimeError(detail)
    update_task(task_id, message="Python paketi kuruldu.", progress=55)

def download_file(task_id: str, url: str, target: Path, label: str):
    if target.exists() and target.stat().st_size > 1024:
        update_task(task_id, message=f"{label}: dosya zaten mevcut.", progress=90)
        return
    temp = target.with_suffix(target.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "TurkceSesliOkuyucu/2.2"})
    update_task(task_id, message=f"{label} indiriliyor...", progress=60)
    try:
        with urllib.request.urlopen(req, timeout=45) as response, open(temp, "wb") as out:
            total = int(response.headers.get("Content-Length", "0") or 0)
            done = 0
            started = time.monotonic()
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                done += len(chunk)
                if total:
                    pct = min(89, 60 + int(done * 29 / total))
                    elapsed = max(0.1, time.monotonic() - started)
                    speed = done / elapsed / 1048576
                    update_task(task_id, progress=pct,
                                message=f"{label}: %{int(done * 100 / total)} · {done/1048576:.1f} / {total/1048576:.1f} MB · {speed:.2f} MB/sn")
        if temp.stat().st_size < 1024:
            raise RuntimeError(f"{label} dosyası beklenenden küçük; indirme doğrulanamadı.")
        temp.replace(target)
    except Exception:
        try:
            temp.unlink(missing_ok=True)
        except OSError:
            pass
        raise

def _quiet_model_call(callable_):
    """Hugging Face/tqdm yüzde satırlarını konsola dökmeden model çağrısını yürütür."""
    with open(os.devnull, "w", encoding="utf-8", errors="ignore") as sink:
        with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
            return callable_()

def _verify_voice(voice_id: str, task_id: str):
    row = next((v for v in VOICE_CATALOG if v["id"] == voice_id), None)
    if not row:
        raise RuntimeError("Bilinmeyen ses seçimi.")
    engine = row["engine_id"]
    update_task(task_id, state="running", progress=None,
                message="Ses motoru başlatılıyor; kısa Türkçe deneme üretimi yapılıyor...")
    test_path = OUTPUT_DIR / f".verify_{task_id}.{'mp3' if engine == 'edge' else 'wav'}"
    try:
        phrase = "Çağrı, çiçek, düğün, güzel, ışık, öğretmen, öğrenci, şarkı, üç küçük çocuk bugün Türkçe konuşuyor."
        if engine == "piper":
            if not module_available("piper") or not piper_files_exist(voice_id):
                raise RuntimeError("Piper paketi veya model dosyaları eksik.")
            model = PIPER_MODELS[voice_id]["file"]
            cmd = [sys.executable, "-m", "piper", "-m", str(PIPER_DIR / voice_id / model), "-f", str(test_path)]
            proc = subprocess.run(cmd, input=phrase, text=True, capture_output=True,
                                  encoding="utf-8", errors="replace")
            if proc.returncode:
                raise RuntimeError((proc.stderr or proc.stdout or "Piper ses testi başarısız.")[-2500:])
        elif engine == "yazgi":
            if not module_available("yazgi_tts"):
                raise RuntimeError("Yazgı Python paketi kurulu değil.")
            def make_yazgi():
                from yazgi_tts import YazgiTTS, RATE
                import soundfile as sf
                global _YAZGI
                if _YAZGI is None:
                    _YAZGI = YazgiTTS()
                sf.write(str(test_path), _YAZGI.say(phrase, voice=row["voice"]), RATE)
            _quiet_model_call(make_yazgi)
        elif engine == "ema":
            if not module_available("ema_lightning"):
                raise RuntimeError("EMA Python paketi kurulu değil.")
            def make_ema():
                from ema_lightning import EMA
                global _EMA
                if _EMA is None:
                    _EMA = EMA()
                _EMA.say(phrase, path=str(test_path), speed=1.0)
            _quiet_model_call(make_ema)
        else:
            raise RuntimeError("Bu ses için yerel doğrulama uygulanamaz.")
        if not test_path.exists() or test_path.stat().st_size < 1000:
            raise RuntimeError("Ses motoru geçerli bir deneme dosyası oluşturamadı.")
        return {"verified": True, "test_bytes": test_path.stat().st_size,
                "message": "Ses üretim testi başarılı. Doğal telaffuz kalitesi ayrıca dinlenerek değerlendirilmelidir."}
    finally:
        test_path.unlink(missing_ok=True)

def install_worker(task_id: str, voice_id: str):
    try:
        row = next((v for v in VOICE_CATALOG if v["id"] == voice_id), None)
        if not row or row["install"] == "none":
            raise RuntimeError("Bu ses için otomatik kurulum desteklenmiyor.")
        kind = row["install"]
        if kind == "piper":
            if not module_available("piper"):
                run_pip(task_id, ["piper-tts"])
            model = PIPER_MODELS[voice_id]
            name, base = model["file"], model["base"]
            model_dir = PIPER_DIR / voice_id
            model_dir.mkdir(parents=True, exist_ok=True)
            download_file(task_id, base + name, model_dir / name, model["name"] + " ONNX modeli")
            download_file(task_id, base + name + ".json", model_dir / (name + ".json"), model["name"] + " yapılandırması")
        elif kind == "yazgi":
            wheel = "yazgi-tts[hub] @ https://huggingface.co/erkamk/yazgi-tts-1/resolve/main/dist/yazgi_tts-0.1.0-py3-none-any.whl"
            if not module_available("yazgi_tts"):
                run_pip(task_id, [wheel, "soundfile"])
            update_task(task_id, message="Yazgı modeli voices/Cache/HuggingFace alanına indiriliyor. Motor indirme yüzdesi sağlamadığı için sahte yüzde gösterilmiyor.", progress=None)
        elif kind == "ema":
            if not module_available("ema_lightning"):
                run_pip(task_id, ["ema-lightning", "--extra-index-url", "https://download.pytorch.org/whl/cpu"])
            update_task(task_id, message="EMA modeli voices/Cache/HuggingFace ve voices/Cache/Torch alanlarına hazırlanıyor. İlerleme bilgisi motor tarafından raporlanmıyor.", progress=None)
        result = _verify_voice(voice_id, task_id)
        update_task(task_id, state="completed", progress=100,
                    message="Kurulum ve ses üretim testi başarılı. " + result["message"], verified=True)
        _logger.info("Kurulum ve ses testi başarılı: %s", voice_id)
    except Exception as exc:
        _logger.exception("Kurulum/doğrulama başarısız: %s", voice_id)
        update_task(task_id, state="failed", message="İşlem başarısız: " + str(exc), error=str(exc), progress=0, verified=False)

def verify_worker(task_id: str, voice_id: str):
    try:
        result = _verify_voice(voice_id, task_id)
        update_task(task_id, state="completed", progress=100,
                    message="Doğrulama başarılı. " + result["message"], verified=True)
        _logger.info("Yeniden doğrulama başarılı: %s", voice_id)
    except Exception as exc:
        _logger.exception("Ses doğrulaması başarısız: %s", voice_id)
        update_task(task_id, state="failed", message="Doğrulama başarısız: " + str(exc), error=str(exc), progress=0, verified=False)

def start_verify(voice_id: str):
    with _TASK_LOCK:
        task_id = uuid.uuid4().hex[:12]
        _TASKS[task_id] = {"id":task_id,"voice_id":voice_id,"state":"running","progress":None,
                           "message":"Doğrulama kuyruğa alındı...","created":time.time(),"updated":time.time()}
    threading.Thread(target=verify_worker, args=(task_id, voice_id), daemon=True).start()
    return task_id

def start_install(voice_id: str):
    with _TASK_LOCK:
        for tid, task in _TASKS.items():
            if task.get("voice_id") == voice_id and task.get("state") == "running":
                return tid, False
        task_id = uuid.uuid4().hex[:12]
        _TASKS[task_id] = {"id":task_id,"voice_id":voice_id,"state":"running","progress":1,"message":"Kurulum kuyruğa alındı...","created":time.time(),"updated":time.time()}
    threading.Thread(target=install_worker, args=(task_id, voice_id), daemon=True).start()
    return task_id, True

def output_path(suffix=".wav"):
    return OUTPUT_DIR / f"speech_{time.strftime('%Y%m%d_%H%M%S')}_{os.getpid()}_{uuid.uuid4().hex[:6]}{suffix}"

async def edge_generate(text: str, voice: str, target: Path, speed: float):
    import edge_tts
    rate = int(round((speed - 1.0) * 100))
    await edge_tts.Communicate(text=text, voice=voice, rate=f"{rate:+d}%").save(str(target))

def generate(text: str, voice_id: str, speed: float = 1.0) -> Path:
    row = next((v for v in VOICE_CATALOG if v["id"] == voice_id), None)
    if not row:
        raise ValueError("Bilinmeyen ses seçimi.")
    engine = row["engine_id"]
    target = output_path(".mp3" if engine == "edge" else ".wav")
    with _LOCK:
        if engine == "edge":
            asyncio.run(edge_generate(text, row["voice"], target, speed))
        elif engine == "ema":
            from ema_lightning import EMA
            global _EMA
            if _EMA is None: _EMA = EMA()
            _EMA.say(text, path=str(target), speed=speed)
        elif engine == "yazgi":
            from yazgi_tts import YazgiTTS, RATE
            import soundfile as sf
            global _YAZGI
            if _YAZGI is None: _YAZGI = YazgiTTS()
            sf.write(str(target), _YAZGI.say(text, voice=row["voice"]), RATE)
        elif engine == "piper":
            if not module_available("piper") or not piper_files_exist(voice_id):
                raise RuntimeError("Piper paketi veya seçilen ses modeli kurulu değil. Ses kartından kurulum yapın.")
            model = PIPER_MODELS[voice_id]["file"]
            cmd = [sys.executable, "-m", "piper", "-m", str(PIPER_DIR / voice_id / model), "-f", str(target)]
            proc = subprocess.run(cmd, input=text, text=True, capture_output=True, encoding="utf-8", errors="replace")
            if proc.returncode:
                raise RuntimeError(proc.stderr or proc.stdout or "Piper çalıştırılamadı.")
        else:
            raise RuntimeError(row.get("note", "Bu motor henüz entegre edilmedi."))
    if not target.exists() or target.stat().st_size == 0:
        raise RuntimeError("Ses motoru çıktı dosyası oluşturmadı.")
    return target

@app.get("/api/voices")
def api_voices():
    return jsonify(get_status())

@app.get("/api/storage")
def api_storage():
    return jsonify(storage_report())

@app.post("/api/install")
def api_install():
    body = request.get_json(silent=True) or {}
    voice_id = str(body.get("voice", ""))
    row = next((v for v in VOICE_CATALOG if v["id"] == voice_id), None)
    if not row or row["install"] == "none":
        return jsonify(error="Bu seçenek için otomatik kurulum mevcut değil."), 400
    task_id, created = start_install(voice_id)
    return jsonify(task_id=task_id, created=created)

@app.post("/api/verify")
def api_verify():
    body = request.get_json(silent=True) or {}
    voice_id = str(body.get("voice", ""))
    row = next((v for v in VOICE_CATALOG if v["id"] == voice_id), None)
    if not row or row["engine_id"] not in ("ema", "yazgi", "piper"):
        return jsonify(error="Bu ses için yerel doğrulama desteklenmiyor."), 400
    return jsonify(task_id=start_verify(voice_id))

@app.get("/api/install/<task_id>")
def api_install_status(task_id):
    with _TASK_LOCK:
        task = dict(_TASKS.get(task_id, {}))
    if not task:
        return jsonify(error="Kurulum görevi bulunamadı."), 404
    return jsonify(task)

@app.post("/api/speak")
def api_speak():
    body = request.get_json(silent=True) or {}
    text = str(body.get("text", "")).strip()
    voice_id = str(body.get("voice", "edge-emel"))
    try: speed = float(body.get("speed", 1.0))
    except (TypeError, ValueError): speed = 1.0
    speed = max(0.5, min(2.0, speed))
    if not text: return jsonify(error="Lütfen seslendirilecek metni girin."), 400
    if len(text) > 12000: return jsonify(error="Metin en fazla 12.000 karakter olabilir."), 400
    try:
        path = generate(text, voice_id, speed)
        return send_file(path, mimetype="audio/mpeg" if path.suffix == ".mp3" else "audio/wav", as_attachment=False)
    except Exception as exc:
        _logger.exception("Ses üretimi başarısız: voice=%s", voice_id)
        return jsonify(error=str(exc)), 500

@app.get("/")
def index():
    return render_template_string(HTML)

HTML = r"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Türkçe Sesli Okuyucu</title>
<style>
:root{color-scheme:dark;--bg:#10151c;--panel:#19222d;--panel2:#202c39;--line:#304052;--text:#eaf0f7;--muted:#9aabbd;--accent:#79adff;--green:#83d6a5;--amber:#e9c47b;--red:#f09b9b}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px Segoe UI,Arial,sans-serif}
main{max-width:1120px;margin:28px auto;padding:0 18px}.top{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-bottom:18px}
h1{font-size:23px;margin:0 0 4px}.sub{color:var(--muted);font-size:12px}.tag{border:1px solid var(--line);border-radius:20px;padding:7px 11px;color:#c4d5e8;font-size:12px}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:13px;padding:18px;margin-bottom:14px}
label{display:block;font-size:12px;color:#b9c8d8;margin:0 0 7px}
select,textarea,input{width:100%;background:#101820;color:var(--text);border:1px solid var(--line);border-radius:8px;padding:10px;font:inherit;outline:none}
textarea{min-height:145px;resize:vertical;line-height:1.6}select:focus,textarea:focus,input:focus{border-color:var(--accent)}
.grid{display:grid;grid-template-columns:1fr 170px;gap:12px;margin-bottom:13px}
.actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
button{border:0;border-radius:8px;padding:10px 15px;background:var(--accent);color:#08111d;font-weight:650;cursor:pointer}
button.secondary{background:#2a3949;color:#e1eaf4}button.ghost{background:transparent;border:1px solid var(--line);color:var(--text)}button:disabled{opacity:.5;cursor:not-allowed}
#status{margin-top:10px;color:var(--muted);font-size:12px;white-space:pre-wrap}audio{width:100%;margin-top:12px}
.library-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px}.library-head h2{font-size:17px;margin:0}
.filters{display:flex;gap:7px;flex-wrap:wrap}.filters button{font-size:11px;padding:7px 10px}
.voice-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:9px}
.voice{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:12px;display:flex;flex-direction:column;gap:7px;min-height:130px;cursor:pointer}
.voice.selected{border-color:var(--accent)}.voice-top{display:flex;align-items:flex-start;justify-content:space-between;gap:8px}
.voice b{font-size:13px}.voice small{color:var(--muted);font-size:11px;line-height:1.45}
.state{font-size:10px;border:1px solid var(--line);border-radius:20px;padding:4px 7px;white-space:nowrap;color:var(--amber)}
.state.good{color:var(--green);border-color:#416b57}.state.bad{color:var(--red)}
.voice-actions{display:flex;gap:6px;margin-top:auto}.voice-actions button{font-size:11px;padding:7px 9px;flex:1}
.detail{display:none;background:#111a23;border:1px solid var(--line);border-radius:11px;padding:15px;margin-top:12px}
.detail.open{display:block}.detail h3{margin:0 0 6px;font-size:15px}.detail p{margin:4px 0 12px;color:var(--muted);font-size:12px;line-height:1.5}
.progress{height:7px;background:#2b3948;border-radius:9px;overflow:hidden;margin:10px 0}.bar{height:100%;width:0;background:var(--accent);transition:width .2s}.bar.indeterminate{width:34%;animation:progressMove 1.35s ease-in-out infinite}@keyframes progressMove{0%{transform:translateX(-110%)}100%{transform:translateX(330%)}}
.taskmsg{font-size:12px;color:var(--muted);white-space:pre-wrap;overflow-wrap:anywhere}
.note{font-size:11px;color:var(--muted);line-height:1.5;margin-top:10px}
@media(max-width:650px){.grid{grid-template-columns:1fr}.top{align-items:flex-start;flex-direction:column}.panel{padding:13px}}
</style></head><body><main>
<div class="top"><div><h1>Türkçe Sesli Okuyucu</h1><div class="sub">Yerel seslendirme ve model yönetimi</div></div><div class="tag">Windows · Python 3.12 · Yerel uygulama</div></div>
<section class="panel">
<div class="grid"><div><label for="voice">Kullanılacak ses</label><select id="voice"></select></div><div><label for="speed">Konuşma hızı</label><input id="speed" type="number" min=".5" max="2" step=".05" value="1.0"></div></div>
<label for="text">Seslendirilecek metin</label><textarea id="text" placeholder="Okutmak istediğiniz metni buraya yazın...">Merhaba. Türkçe sesli okuyucu hazır.</textarea>
<div class="actions"><button id="speak">Seslendir</button><button class="secondary" id="refresh">Durumları yenile</button><button class="ghost" id="clear">Temizle</button></div>
<div id="status">Ses motorları kontrol ediliyor...</div><audio id="player" controls></audio>
</section>
<section class="panel">
<div class="library-head"><h2>Ses kütüphanesi ve paket yönetimi</h2><div class="filters"><button class="ghost" data-filter="all">Tümü</button><button class="ghost" data-filter="install">Kurulabilir</button><button class="ghost" data-filter="ready">Kullanılabilir</button></div></div>
<div class="voice-list" id="voices"></div>
<div class="detail" id="detail">
<div class="voice-top"><div><h3 id="detailTitle">Ses paketi</h3><p id="detailInfo"></p></div><button class="ghost" id="closeDetail">Kapat</button></div>
<div class="progress"><div class="bar" id="bar"></div></div><div class="taskmsg" id="taskmsg">Kurulum için hazır.</div>
<div class="actions"><button id="installBtn">Paketi indir ve kur</button><button class="secondary" id="verifyBtn">Yalnızca doğrula</button><button class="ghost" id="useBtn">Bu sesi seç</button></div>
</div>
<div class="note">Not: Piper, Yazgı ve EMA model dosyaları/önbellekleri proje içindeki voices klasöründe tutulur. Python çalışma paketleri .venv içinde kalır. Edge Emel/Ahmet çevrim içi hizmettir ve yerel model indirmez. Ses üretim testi dosya oluşturmayı doğrular; telaffuz doğallığını garanti etmez. Enpe, Zerre, Okur, Ahenk, Antalia, Freya, MMS ve XTTS henüz bu sürüme entegre edilmemiştir.</div>
</section>
<section class="panel">
<div class="library-head"><h2>Model depolama alanı</h2><button class="ghost" id="storageRefresh">Boyutları yenile</button></div>
<div class="note" id="storageRoot">Model klasörü okunuyor...</div>
<div id="storageItems" class="note"></div>
<div class="note" id="storageTotal"></div>
</section>
</main>
<script>
const $=id=>document.getElementById(id);let rows=[],selected=null,currentUrl=null,pollHandle=null,activeFilter='all';
function escapeHtml(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function stateClass(s){return ['available','installed'].includes(s)?'good':s==='unavailable'?'bad':''}
function stateText(v){return v.status_text||v.status}
function openDetail(v){selected=v;$('detail').classList.add('open');$('detailTitle').textContent=v.name;$('detailInfo').textContent=(v.engine+' · '+(v.size||v.license||''))+(v.note?' · '+v.note:'');$('taskmsg').textContent=v.can_install?'İndirme ve kurulum başlatılabilir.':(v.note||'Bu ses için otomatik kurulum mevcut değil.');$('bar').style.width='0%';$('bar').classList.remove('indeterminate');$('installBtn').disabled=!v.can_install;$('installBtn').textContent=v.status==='installed'?'Paketi yeniden kur':'Paketi indir ve kur';$('verifyBtn').disabled=!['ema','yazgi','piper'].includes(v.engine_id)||v.status!=='installed';$('useBtn').disabled=!['available','installed','package_only'].includes(v.status);$('voice').value=v.id}
function render(){const select=$('voice');const old=select.value;select.innerHTML='';$('voices').innerHTML='';
for(const v of rows){const opt=document.createElement('option');opt.value=v.id;opt.textContent=v.name+' — '+stateText(v);opt.disabled=!['available','installed','package_only'].includes(v.status);select.append(opt)}
if(old && [...select.options].some(o=>o.value===old&&!o.disabled))select.value=old;else if([...select.options].some(o=>o.value==='edge-emel'&&!o.disabled))select.value='edge-emel';
const visible=rows.filter(v=>activeFilter==='all'||(activeFilter==='install'&&v.can_install&&v.status!=='installed')||(activeFilter==='ready'&&['available','installed','package_only'].includes(v.status)));
for(const v of visible){const div=document.createElement('div');div.className='voice'+(selected&&selected.id===v.id?' selected':'');div.innerHTML=`<div class="voice-top"><b>${escapeHtml(v.name)}</b><span class="state ${stateClass(v.status)}">${escapeHtml(stateText(v))}</span></div><small>${escapeHtml(v.engine)}<br>${escapeHtml(v.size||v.license||'')}<br>${escapeHtml(v.note||'')}</small><div class="voice-actions"><button class="ghost detailBtn">Ayrıntılar</button><button class="${v.can_install?'':'ghost'} actionBtn" ${v.can_install?'':'disabled'}>${v.can_install?(v.status==='installed'?'Ayrıntılar / doğrula':'Yükle'):'Entegrasyon yok'}</button></div>`;
div.querySelector('.detailBtn').onclick=()=>openDetail(v);div.querySelector('.actionBtn').onclick=()=>openDetail(v);div.onclick=e=>{if(e.target.tagName!=='BUTTON')openDetail(v)};$('voices').append(div)}
}
async function loadVoices(){try{const r=await fetch('/api/voices');if(!r.ok)throw Error('Ses listesi alınamadı.');rows=await r.json();render()}catch(e){$('status').textContent='Ses listesi hatası: '+e.message}}
async function loadStorage(){try{const r=await fetch('/api/storage');if(!r.ok)throw Error('Depolama bilgisi alınamadı.');const d=await r.json();$('storageRoot').textContent='Tüm yerel ses modellerinin kökü: '+d.root;$('storageItems').innerHTML=d.items.map(x=>'<div><b>'+escapeHtml(x.name)+': '+escapeHtml(x.size)+'</b><br><small>'+escapeHtml(x.path)+'</small><br><small>'+escapeHtml(x.note||'')+'</small></div>').join('<br>')+'<br><div><b>Üretilen sesler:</b><br><small>'+escapeHtml(d.outputs)+'</small></div><div><b>Python paketleri (.venv):</b><br><small>'+escapeHtml(d.python_packages)+'</small></div><div><b>Hata kayıtları:</b><br><small>'+escapeHtml(d.logs)+'</small></div><div>'+escapeHtml(d.edge_note)+'</div>';$('storageTotal').textContent='Toplam model/önbellek alanı: '+d.total}catch(e){$('storageRoot').textContent='Depolama bilgisi okunamadı: '+e.message}}
async function startTask(endpoint,buttonLabel){if(!selected)return;const btn=endpoint==='/api/install'?'installBtn':'verifyBtn';$(btn).disabled=true;$('taskmsg').textContent=endpoint==='/api/install'?'Kurulum başlatılıyor...':'Doğrulama başlatılıyor...';try{const r=await fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({voice:selected.id})});const data=await r.json();if(!r.ok)throw Error(data.error||'İşlem başlatılamadı.');pollTask(data.task_id,btn)}catch(e){$('taskmsg').textContent='HATA: '+e.message;$(btn).disabled=false}}
async function installSelected(){return startTask('/api/install','Kurulum')}
async function verifySelected(){return startTask('/api/verify','Doğrulama')}
async function pollTask(id,sourceButton){if(pollHandle)clearInterval(pollHandle);let finished=false;const poll=async()=>{try{const r=await fetch('/api/install/'+id);const t=await r.json();if(!r.ok)throw Error(t.error||'Görev okunamadı');if(t.progress===null||t.progress===undefined){$('bar').classList.add('indeterminate');$('bar').style.width='34%'}else{$('bar').classList.remove('indeterminate');$('bar').style.width=(t.progress||0)+'%'}$('taskmsg').textContent=t.message||t.state;if(t.state==='completed'||t.state==='failed'){finished=true;if(pollHandle)clearInterval(pollHandle);pollHandle=null;$('installBtn').disabled=false;$('verifyBtn').disabled=false;$('installBtn').textContent=t.state==='completed'?'Kurulum tamamlandı':'Tekrar dene';$('bar').classList.remove('indeterminate');await loadVoices();const fresh=rows.find(v=>v.id===selected.id);if(fresh){selected=fresh;$('useBtn').disabled=!['available','installed','package_only'].includes(fresh.status);$('verifyBtn').disabled=!['ema','yazgi','piper'].includes(fresh.engine_id)||fresh.status!=='installed'}}}catch(e){finished=true;$('taskmsg').textContent='Durum alınamadı: '+e.message;if(pollHandle)clearInterval(pollHandle);pollHandle=null;$('installBtn').disabled=false;$('verifyBtn').disabled=false}};await poll();if(!finished)pollHandle=setInterval(poll,2500)}
$('installBtn').onclick=installSelected;$('verifyBtn').onclick=verifySelected;$('closeDetail').onclick=()=>$('detail').classList.remove('open');$('useBtn').onclick=()=>{if(selected){$('voice').value=selected.id;$('status').textContent=selected.name+' seçildi.'}};
$('speak').onclick=async()=>{const text=$('text').value.trim();if(!text){$('status').textContent='Önce metin girin.';return}$('speak').disabled=true;$('status').textContent='Ses hazırlanıyor...';try{const r=await fetch('/api/speak',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text,voice:$('voice').value,speed:$('speed').value})});if(!r.ok){const e=await r.json();throw Error(e.error||'Ses üretilemedi.')}const blob=await r.blob();if(currentUrl)URL.revokeObjectURL(currentUrl);currentUrl=URL.createObjectURL(blob);$('player').src=currentUrl;await $('player').play();$('status').textContent='Ses üretildi.'}catch(e){$('status').textContent='HATA: '+e.message}finally{$('speak').disabled=false}};
$('refresh').onclick=()=>{loadVoices();loadStorage()};$('storageRefresh').onclick=loadStorage;$('clear').onclick=()=>{$('text').value='';$('status').textContent='Metin temizlendi.'};document.querySelectorAll('[data-filter]').forEach(b=>b.onclick=()=>{activeFilter=b.dataset.filter;render()});loadVoices();loadStorage();
</script></body></html>"""

if __name__ == "__main__":
    host, port = "127.0.0.1", 8765
    url = f"http://{host}:{port}"
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    print("Türkçe Sesli Okuyucu başlatılıyor:", url)
    print("Model klasörü:", VOICE_DIR)
    print("Ayrıntılı hata kaydı:", LOG_DIR / "app.log")
    print("Kapatmak için bu pencereyi kapatın veya CTRL+C basın.")
    app.run(host=host, port=port, debug=False, threaded=True)
