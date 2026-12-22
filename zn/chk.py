import re,subprocess
t=open('/home/claude/osaka-trip/plan/index.html',encoding='utf8').read()
m=re.search(r'<script[^>]*id="appsrc"[^>]*>(.*?)</script>',t,re.S);open('/tmp/appsrc.mjs','w').write(m.group(1))
print('app',subprocess.run(['node','--check','/tmp/appsrc.mjs'],capture_output=True,text=True).stderr[:900])
for i,m in enumerate(re.finditer(r'<script(?![^>]*(?:src=|appsrc|json|importmap))[^>]*>(.*?)</script>',t,re.S)):
  open('/tmp/s.js','w').write(m.group(1));r=subprocess.run(['node','--check','/tmp/s.js'],capture_output=True,text=True)
  if r.returncode:print(i,r.stderr[:400])
