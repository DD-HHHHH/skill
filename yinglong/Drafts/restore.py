"""Reassemble the editable Figma source from this checkout."""
from pathlib import Path
from hashlib import sha256
from tempfile import NamedTemporaryFile
import argparse
import os

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output', type=Path)
output = parser.parse_args().output
digest = sha256()
with NamedTemporaryFile(dir=output.parent, delete=False) as temp:
    path = Path(temp.name)
try:
    with path.open('wb') as stream:
        for i in range(1, 10):
            part = Path(__file__).parent / 'source' / f'Drafts.fig.{i:03}'
            data = part.read_bytes()
            digest.update(data)
            stream.write(data)
    if digest.hexdigest() != 'a9a8b84ec8a88edf5f994ce658218e98d6cf49443dc9ed091a252dd198d4192a':
        raise ValueError('分卷校验失败')
    os.link(path, output)
finally:
    path.unlink()
