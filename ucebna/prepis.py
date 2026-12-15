"""Přepis řeči s časy slov (faster-whisper, GPU NVIDIA, fallback CPU).

  python -m ucebna.prepis <audio> [--out prepis.json] [--od 12.5 --do 40]

Výstup:
  prepis.json  – segmenty + slova {w, s, e, p}
  prepis.txt   – čitelný přepis s časy (pro výběr pokusů); čti jen jeho části
"""
import argparse, os, sys, pathlib, subprocess, tempfile
from .config import cfg, jsave, ffmpeg


def _cuda_dll_paths():
    """Na Windows přidá DLL z pip balíčků nvidia-* (cublas, cudnn) do hledání."""
    if os.name != 'nt':
        return
    try:
        import nvidia
        base = pathlib.Path(nvidia.__path__[0])
        for bin_dir in base.glob('*/bin'):
            os.add_dll_directory(str(bin_dir))
            os.environ['PATH'] = str(bin_dir) + os.pathsep + os.environ['PATH']
    except Exception:
        pass


def model():
    _cuda_dll_paths()
    from faster_whisper import WhisperModel
    c = cfg()['prepis']
    if c.get('zarizeni', 'cuda') == 'cuda':
        try:
            return WhisperModel(c['model'], device='cuda', compute_type='float16')
        except Exception as e:
            print('CUDA nedostupná, jedu na CPU:', str(e)[:200], file=sys.stderr)
    return WhisperModel('small', device='cpu', compute_type='int8')


def to16k(src, od=None, do=None):
    tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False).name
    cmd = [ffmpeg(), '-v', 'error', '-y']
    if od is not None:
        cmd += ['-ss', str(od)]
    if do is not None:
        cmd += ['-to', str(do)]
    cmd += ['-i', str(src), '-ac', '1', '-ar', '16000', tmp]
    subprocess.run(cmd, check=True)
    return tmp


def prepis(src, od=None, do=None, m=None, initial_prompt=None):
    m = m or model()
    wav = to16k(src, od, do)
    off = od or 0.0
    segs, info = m.transcribe(wav, language=cfg()['prepis'].get('jazyk', 'cs'), word_timestamps=True,
                              vad_filter=True, vad_parameters=dict(min_silence_duration_ms=300),
                              beam_size=5, condition_on_previous_text=False, initial_prompt=initial_prompt)
    out = []
    for s in segs:
        words = [{'w': w.word.strip(), 's': round(w.start + off, 3), 'e': round(w.end + off, 3), 'p': round(w.probability, 2)}
                 for w in (s.words or [])]
        out.append({'s': round(s.start + off, 3), 'e': round(s.end + off, 3), 't': s.text.strip(), 'words': words})
    os.unlink(wav)
    return out


def txt(segs):
    lines = []
    for s in segs:
        lines.append(f"[{s['s']:8.2f}–{s['e']:8.2f}] {s['t']}")
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('--out'); ap.add_argument('--od', type=float); ap.add_argument('--do', type=float)
    ap.add_argument('--prompt', help='slovník (názvy, termíny) pro přesnější přepis')
    a = ap.parse_args()
    segs = prepis(a.src, a.od, a.do, initial_prompt=a.prompt)
    out = pathlib.Path(a.out or pathlib.Path(a.src).with_suffix('.prepis.json'))
    jsave({'zdroj': str(a.src), 'segmenty': segs}, out)
    out.with_suffix('.txt').write_text(txt(segs), encoding='utf-8')
    print(f'{len(segs)} segmentů → {out} (+ .txt)')


if __name__ == '__main__':
    main()
