# 브리핑 전부 넘겨 보기: 잘린 글, 사진, 가로 넘침, 뒤로 가기
import asyncio,sys,json
W,H=map(int,sys.argv[1].split('x'))
src=open('/tmp/ds5.py').read().split('asyncio.run')[0]
a=src.index("    for i,k in enumerate(sys.argv[3:]):");b=src.index("    await b.close()")
body='''
    await pg.evaluate("rtGo('day3')");await asyncio.sleep(.5)
    out=[];tot=0
    for d in range(6):
      await pg.evaluate(f"rtGo('brief/{d}')");await asyncio.sleep(.5)
      while True:
        tot+=1
        r=await pg.evaluate("""()=>{const b=$('#big');if(b.hidden||!BF)return null;const s=b.querySelector('.bs'),o=[];if(s.scrollWidth>s.clientWidth+1)o.push('가로 넘침');const ov=s.scrollHeight-s.clientHeight;if(ov>2)o.push('세로 '+ov);for(const e of b.querySelectorAll('h1,h2,p,li,b,em,time,small,span')){if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline'&&getComputedStyle(e).overflow==='hidden')o.push('잘림 '+e.textContent.slice(0,30));const r=e.getBoundingClientRect();if(r.right>innerWidth+1&&r.width)o.push('밖 '+e.textContent.slice(0,30))}if(/undefined|NaN|null/.test(b.textContent))o.push('이상한 글 '+b.textContent.slice(0,80));if(/에 나가요/.test(b.textContent)&&/(^|[^분시])에 나가요/.test(b.textContent))o.push('빈 시각');return{d:BF.d,i:BF.i,n:bfS(BF.d).length,o}}""")
        if not r or r['d']!=d-1:break
        if r['o']:out.append((r['d'],r['i'],r['o']))
        last=r['i']==r['n']-1
        if last:break
        await pg.evaluate("bfGo(1)");await asyncio.sleep(.12)
      await pg.evaluate("document.querySelector('#big [data-bigx]').click()");await asyncio.sleep(.35)
      st=await pg.evaluate("[$('#big').hidden,!BF,location.hash,HSS.join(' > ')]")
      if not(st[0] and st[1]):out.append(('닫기',d,st))
    print(W,H,'장',tot,'걸린 것',len(out))
    for o in out:print('  ',o)
    # 뒤로 가기로 닫기
    await pg.evaluate("rtGo('day2')");await asyncio.sleep(.4);await pg.evaluate("rtGo('brief/2')");await asyncio.sleep(.4);await pg.go_back();await asyncio.sleep(.6)
    print('뒤로 가기',await pg.evaluate("[$('#big').hidden,!BF,tab,day,location.hash]"))
    # 글로 보내기
    print((await pg.evaluate("bfTxt(1)"))[:900])
    print('오류',bad[:5])
'''
src=src[:a]+body+src[b:src.index("  from PIL import Image")]
exec(src);asyncio.run(main())
