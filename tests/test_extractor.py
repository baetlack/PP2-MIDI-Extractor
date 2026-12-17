import sys, unittest, tempfile, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from extractor import scan, extract
MIDI=bytes.fromhex('4d546864000000060000000100604d54726b0000000400ff2f00')
class Tests(unittest.TestCase):
    def test_scan(self): self.assertEqual(list(scan(b'junk'+MIDI+b'gap'+MIDI)),[MIDI,MIDI])
    def test_truncated(self): self.assertEqual(list(scan(MIDI[:-1])),[])
    def test_zip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); z=p/'backup.zip'
            with zipfile.ZipFile(z,'w') as f: f.writestr('Piano Partner 2(jp.co.roland.PianoPartner2).bak',MIDI)
            a=extract(z,p/'out'); b=extract(z,p/'out'); self.assertNotEqual(a,b); self.assertEqual(a[0].read_bytes(),MIDI)
    def test_bak(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); f=p/'test.bak'; f.write_bytes(MIDI); self.assertEqual(len(extract(f,p/'out')),1)
if __name__=='__main__': unittest.main()
