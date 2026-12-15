"""Mix Shortu (a výjimečně long videa, jen na Honzův pokyn): hlas + efekty + hudba → −14 LUFS.

  python -m ucebna.mix --hlas hlas.wav [--sfx sfx.wav] [--hudba hudba.wav] --out mix.wav
"""
import argparse, json, tempfile, os
from .config import cfg, ffmpeg, run


def mix(hlas, out, sfx=None, hudba=None):
    z = cfg()['zvuk']
    tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False).name
    # 1) hlas: HPF + jemná komprese, 2-průchodová normalizace
    chain = 'highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2'
    r = run([ffmpeg(), '-hide_banner', '-i', hlas, '-af', f'{chain},loudnorm=I={z["loudness_short"]}:TP={z["true_peak"]}:LRA=9:print_format=json', '-f', 'null', '-'])
    js = r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}') + 1]
    m = json.loads(js)
    ln = (f'loudnorm=I={z["loudness_short"]}:TP={z["true_peak"]}:LRA=9:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:'
          f'measured_LRA={m["input_lra"]}:measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true')
    run([ffmpeg(), '-v', 'error', '-y', '-i', hlas, '-af', f'{chain},{ln}', '-ar', '48000', '-ac', '2', tmp])
    inputs, filt, labels = ['-i', tmp], [], ['[0:a]']
    k = 1
    if sfx:
        inputs += ['-i', sfx]; filt.append(f'[{k}:a]volume=1.0[s]'); labels.append('[s]'); k += 1
    if hudba:
        # hudba pod hlasem: hlasitost dle configu + ducking pod řečí (sidechain)
        inputs += ['-i', hudba]
        filt.append(f'[{k}:a]volume={10 ** (z["hudba_db"] / 20) * 4:.4f}[h0]')
        filt.append('[0:a]asplit=2[v0][vk]')
        filt.append('[h0][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[h]')
        labels[0] = '[v0]'; labels.append('[h]'); k += 1
    filt.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.89:level=false[a]')
    run([ffmpeg(), '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(filt), '-map', '[a]', '-ar', '48000', out])
    os.unlink(tmp)
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--hlas', required=True); ap.add_argument('--sfx'); ap.add_argument('--hudba'); ap.add_argument('--out', required=True)
    a = ap.parse_args(); mix(a.hlas, a.out, a.sfx, a.hudba); print('→', a.out)


if __name__ == '__main__':
    main()
