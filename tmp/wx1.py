import asyncio,os,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None);c=await b.new_context(viewport={'width':390,'height':760},service_workers='block');pg=await c.new_page()
    await pg.goto('https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html#now');await asyncio.sleep(9)
    print(json.dumps(await pg.evaluate("WD"),ensure_ascii=False));await b.close()
asyncio.run(main())
