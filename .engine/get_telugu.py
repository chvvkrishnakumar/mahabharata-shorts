"""Install the pinned Telugu ONNX voice pack, checking every file before use."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / '.voice/hima'
REVISION = '8fd92e3956163815892f6adcf7e3aae91e70272b'


def install():
    for name, expected in json.loads(Path(__file__).with_name('voice-files.json').read_text()).items():
        path = MODEL / name
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        pending = path.with_suffix('.download')
        url = f'https://huggingface.co/Prahaladha/hima-tts-nano-te-ONNX/resolve/{REVISION}/{name}'
        subprocess.run(['curl','--retry','4','--proto','=https','--proto-redir','=https',
                        '-fsSL',url,'-o',str(pending)],check=True)
        if hashlib.sha256(pending.read_bytes()).hexdigest() != expected:
            raise ValueError('Telugu voice verification failed for '+name)
        pending.replace(path)


if __name__ == '__main__':
    install()
