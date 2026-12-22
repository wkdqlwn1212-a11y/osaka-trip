import asyncio,sys,time,os,json
sys.argv=['x','/tmp/none']
src=open('/home/claude/qa_lay.py').read()
i=src.index("        steps=json.load(open(sys.argv[1]))")
body='''        pg.on('framenavigated',lambda f:print('이동',f.url,flush=True))
        pg.on('dialog',lambda d:print('대화창',d.type,d.message[:100],flush=True))
        cdp=await pg.context.new_cdp_session(pg);await cdp.send('Debugger.enable')
        cdp.on('Debugger.paused',lambda e:(print('멈춘 곳',[(c['functionName'],c['location']['lineNumber'],c['location'].get('columnNumber')) for c in e['callFrames'][:12]],flush=True)))
        async def q(name,c,to=25):
            t=time.time();f=asyncio.ensure_future(pg.evaluate(c))
            d,_=await asyncio.wait([f],timeout=to)
            if d:
                try:r=str(f.result())[:4200]
                except Exception as e:r='오류 '+str(e)[:300]
            else:r='안 끝남'
            print(name,round(time.time()-t,1),r,flush=True)
        D="(async()=>{const o={};for(const k of['d1','d2','d3','d4','d5']){setTimeout(()=>document.querySelector('[data-d='+k+']').click(),10);await new Promise(r=>setTimeout(r,700));o[k]=[...document.querySelectorAll('.tl.vw>li')].map(e=>(e.querySelector('time')||{}).innerText+' '+((e.querySelector('.no')||{}).innerText||'-')+' '+(e.querySelector('b')||{}).innerText.split(String.fromCharCode(10)).join(' ').slice(0,30)+(e.querySelector('.wb')?' ⚠'+e.querySelector('.wb').innerText.slice(0,60):''))}return JSON.stringify(o)})()"
        L="(()=>[...document.querySelectorAll('.tl.vw>li')].map(e=>(e.querySelector('time')||{}).innerText+' '+((e.querySelector('div>b')||{}).innerText||'')+(e.querySelector('.wb')?' !!'+e.querySelector('.wb').innerText:'')).join(' | '))()"
        for D0,id,ks in(('d3','d3lun','ba'),('d3','d3din','ba')):
            await q('날',"setTimeout(()=>document.querySelector('[data-d=%s]').click(),20)"%D0);await asyncio.sleep(1)
            for k in ks:
                await q(id+k,"setTimeout(()=>document.querySelector('[data-dec=%s][data-k=%s]').click(),20)"%(id,k));await asyncio.sleep(1.6);await q('  →',L)
        for l in logs[-12:]:print(l)
        os._exit(0)
asyncio.run(main())
'''
exec(compile('import time\n'+src[:i]+body,'q','exec'))
