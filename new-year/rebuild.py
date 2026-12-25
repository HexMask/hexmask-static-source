from pathlib import Path
from PIL import Image
import struct,hashlib,sys,json,tarfile,io
root=Path(__file__).resolve().parent
edition=sys.argv[1]
assert edition in ('standard','plasma')
items=json.loads((root/(edition+'.json')).read_text())
theme='hexmask-new-year-'+edition
with tarfile.open(sys.argv[2],'x:gz') as tar:
 for name,m in items.items():
  ti=tarfile.TarInfo(theme+'/'+name)
  if 'link' in m:
   ti.type=bytes.fromhex(m['type']);ti.linkname=m['link'];tar.addfile(ti);continue
  if 'atlas' in m:
   im=Image.open(root/m['atlas']).convert('RGBA')
   buf=bytearray(bytes.fromhex(m['head']))
   for x,w,h,head in m['parts']:
    buf.extend(bytes.fromhex(head))
    buf.extend(im.crop((0,x,w,x+h)).tobytes('raw','BGRA'))
   data=bytes(buf)
  else:data=bytes.fromhex(m['data'])
  if '--verify' in sys.argv:assert hashlib.sha256(data).hexdigest()==m['sha256'],name
  ti.size=len(data);tar.addfile(ti,io.BytesIO(data))
