import json, pathlib, subprocess, shutil
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS_REPO = ROOT / 'assets'
FONTS = ASSETS_REPO / 'fonts'


def cfg():
    with open(ROOT / 'config.yaml', encoding='utf-8') as f:
        return yaml.safe_load(f)


def cesta(klic):
    p = pathlib.Path(cfg()['cesty'][klic])
    if not p.exists():  # vývoj mimo PC Honzík
        p = ROOT / '_lokalne' / klic
        p.mkdir(parents=True, exist_ok=True)
    return p


def ffmpeg():
    return shutil.which('ffmpeg') or 'ffmpeg'


def run(cmd, **kw):
    """Spustí příkaz, při chybě vypíše konec stderr."""
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} selhal:\n{r.stderr[-2000:]}")
    return r


_NVENC = None


def has_nvenc():
    """True jen když NVENC opravdu zakóduje snímek (ffmpeg ho může mít, i když GPU chybí)."""
    global _NVENC
    if _NVENC is None:
        try:
            r = subprocess.run([ffmpeg(), '-v', 'error', '-f', 'lavfi', '-i', 'color=black:s=256x256:d=0.2', '-c:v', 'h264_nvenc', '-f', 'null', '-'],
                               capture_output=True, text=True, timeout=30)
            _NVENC = r.returncode == 0
        except Exception:
            _NVENC = False
    return _NVENC


def jload(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jsave(obj, p):
    pathlib.Path(p).parent.mkdir(parents=True, exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
