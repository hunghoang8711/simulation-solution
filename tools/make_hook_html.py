"""Tạo bản HTML có hook window.__S (trạng thái SIM: t, fed, done, cyc, log) từ file đã ghép.
Dùng: python3 -I tools/make_hook_html.py <in.html> <out.html>
Sau đó: NODE_PATH=$(npm root -g) node tools/measure_sim.js <out.html>  (cần GPU; SwiftShader chạy ~0,02 s mô phỏng/s)."""
import sys
s=open(sys.argv[1],encoding='utf-8').read()
k='/* spd: hệ số tốc độ cobot (vùng camera AI)'
assert s.count(k)==1
i=s.index(k); j=s.rfind('const S={',0,i); semi=s.rfind(';',j,i)
open(sys.argv[2],'w',encoding='utf-8').write(s[:semi+1]+'window.__S=S;'+s[semi+1:])
