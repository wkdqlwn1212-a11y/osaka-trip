import asyncio,sys,json
sys.argv=['x']
src=open('/tmp/ev2.py').read().split('asyncio.run')[0].replace("for q in sys.argv[1:]:print(json.dumps(await pg.evaluate(q),ensure_ascii=False))","""
    for d in range(5):
      await pg.evaluate(f'simStart({d})');await asyncio.sleep(.7)
      QQ=await pg.evaluate("cdL().map(c=>{const f=asIf(c,()=>fmT());return [c.t,c.a.gid,c.j??'',f?f.h+' | '+f.l.join(' '):'없음']})")
      print('=====',d+1)
      for r in QQ:print(*r)
""")
exec(src);asyncio.run(main())
