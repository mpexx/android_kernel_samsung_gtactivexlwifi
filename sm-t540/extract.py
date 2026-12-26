"""Extract only the seven non-source inputs from the published SM-T540 ROM."""
from pathlib import Path
import gzip, hashlib, struct, sys, zipfile, zlib
if len(sys.argv)!=3:
    raise SystemExit('usage: python3 sm-t540/extract.py ROM.zip OUT')
rom=Path(sys.argv[1])
out=Path(sys.argv[2]).resolve()
fw=Path(__file__).resolve().parents[2]/'los-system49/system13/gpu-fw'
if out.parent!=fw.parents[2]:
    raise SystemExit('Place OUT next to the kernel repository, as in README.md')
with rom.open('rb') as f:
    if hashlib.file_digest(f,'sha256').hexdigest()!='ade5fbe7505c4f98f04ffb778b6cc418e44eaa2c743898210d75da689724b84f':
        raise ValueError('Expected the signed 20261226 release ZIP')
with zipfile.ZipFile(rom) as z:
    boot=gzip.decompress(z.read('boot.img.gz'))
page=struct.unpack_from('<I',boot,36)[0]
kernel=zlib.decompress(boot[page:],31)
if hashlib.sha256(kernel).hexdigest()!='4c0deddce000fb4264037f743da9b92c082d1d0a56736e1dd8cb5d145de73a0e':
    raise ValueError('Unexpected kernel image')
inputs={'system.cpio.gz': (41711168, 2481742), 'a615_zap.b00': (24543664, 148), 'a615_zap.b01': (24543824, 6536), 'a615_zap.b02': (24550368, 1968), 'a615_zap.mdt': (24536976, 6684), 'a630_gmu.bin': (24504208, 32768), 'a630_sqe.fw': (24471904, 32304)}
for name,(offset,size) in inputs.items():
    p=(out if name=='system.cpio.gz' else fw)/name
    p.parent.mkdir(parents=True,exist_ok=True)
    data=kernel[offset:offset+size]
    if not p.exists():
        with p.open('xb') as f: f.write(data)
    if p.read_bytes()!=data: raise ValueError('Conflicting file: '+name)
    print(name,size)
