cd /home/claude/v42 && python3 web/build.py | tail -1 && python3 -c "
import re
h=open('/home/claude/osaka-trip/plan/map2d.html').read();open('/tmp/m2.js','w').write('\n;\n'.join(re.findall(r'<script>(.*?)</script>',h,re.S)))" && node --check /tmp/m2.js && echo JS_OK
