"""Kiểm vùng KEEP/BOUNDARY/SHARED trong src/<bien-the> không bị sửa.
Dùng:  python3 -I tools/check_frozen.py src/line34 --baseline data/line34_frozen_hash.json            (kiểm)
       python3 -I tools/check_frozen.py src/line34 --baseline data/line34_frozen_hash.json --write     (ghi mốc)
Băm từng khoảng dòng trong data/line34_vung.json (chỉ file part đơn lẻ có dòng cụ thể) và các file
trọn vẹn thuộc KEEP; ghi nhận sha256."""
import sys,json,hashlib,os,re,glob
src=sys.argv[1]; bl=sys.argv[sys.argv.index('--baseline')+1]; write='--write' in sys.argv
vung=json.load(open(os.path.join(os.path.dirname(bl) or '.','line34_vung.json'),encoding='utf-8'))
def files(spec):
    out=[]
    for tok in re.split(r',\s*',spec):
        tok=tok.strip()
        m=re.match(r'^(\d{3})\.\.(\d{3}) ',tok)
        if m:
            for n in range(int(m[1]),int(m[2])+1): out+=glob.glob(f'{src}/{n:03d}-*')
        else:
            tok=tok.split(' ')[0]
            out+=glob.glob(os.path.join(src,tok)) if '-' in tok else []
    return sorted(set(out))
res={}
for r in vung['ranges']:
    if r['zone'] not in ('KEEP','BOUNDARY','SHARED'): continue
    for fp in files(r['file']):
        data=open(fp,'rb').read()
        if r['lines']!='all':
            a,b=map(int,r['lines'].split('-')); data=b'\n'.join(data.split(b'\n')[a-1:b])
        res[f"{r['id']}:{os.path.basename(fp)}:{r['lines']}"]=hashlib.sha256(data).hexdigest()
if write:
    json.dump(res,open(bl,'w'),indent=1); print('ghi',len(res),'mốc'); sys.exit()
old=json.load(open(bl)); bad=[k for k in old if res.get(k)!=old[k]]
print('OK: vùng giữ nguyên không đổi' if not bad else 'ĐÃ ĐỔI: '+', '.join(bad)); sys.exit(1 if bad else 0)
