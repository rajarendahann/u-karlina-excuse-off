import os
from pathlib import Path
import shutil

def main():
    bot_dir = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = bot_dir / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / 'entry.txt'
    shutil.copy(src, dst) # copy entry to output

if __name__ == '__main__':
    main()
