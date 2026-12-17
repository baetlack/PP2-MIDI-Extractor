"""Read-only extraction of embedded Standard MIDI Files."""
from pathlib import Path
import struct
import zipfile

PACKAGE = 'jp.co.roland.pianopartner2'


def scan(data):
    pos = 0
    while (start := data.find(b'MThd', pos)) != -1:
        pos = start + 4
        if start + 14 > len(data):
            continue
        size, fmt, tracks, division = struct.unpack_from('>IHHH', data, start + 4)
        if size != 6 or fmt not in (0, 1, 2) or not tracks or not division or (fmt == 0 and tracks != 1):
            continue
        end = start + 14
        for _ in range(tracks):
            if end + 8 > len(data) or data[end:end+4] != b'MTrk':
                break
            end += 8 + struct.unpack_from('>I', data, end + 4)[0]
            if end > len(data):
                break
        else:
            yield data[start:end]
            pos = end


def extract(source, output, log=lambda _: None):
    source, output = Path(source), Path(output)
    results = []
    def save(data):
        for midi in scan(data):
            output.mkdir(parents=True, exist_ok=True)
            n = 1
            while True:
                path = output / f'PP2_Record_{n:03d}.mid'
                try:
                    with path.open('xb') as f:
                        f.write(midi)
                    break
                except FileExistsError:
                    n += 1
            results.append(path)
            log(str(path))
    if source.suffix.lower() == '.zip':
        with zipfile.ZipFile(source) as z:
            entries = [i for i in z.infolist() if not i.is_dir() and i.filename.lower().endswith('.bak') and PACKAGE in i.filename.lower()]
            if not entries:
                raise ValueError('No Piano Partner 2 BAK found in ZIP.')
            for entry in entries:
                log(entry.filename)
                save(z.read(entry))
    elif source.suffix.lower() == '.bak':
        save(source.read_bytes())
    else:
        raise ValueError('Select a ZIP or BAK file.')
    return results
