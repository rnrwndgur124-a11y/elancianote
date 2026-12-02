import glob, asyncio
from playwright.async_api import async_playwright
pages=['/'+p[:-10] for p in glob.glob('**/index.html',recursive=True)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        out=[]
        for vw,name in [(390,'phone'),(1280,'pc')]:
            ctx=await b.new_context(viewport={'width':vw,'height':900})
            for u in sorted(pages):
                pg=await ctx.new_page(); errs=[]
                pg.on('pageerror',lambda e,errs=errs: errs.append(str(e)[:120]))
                pg.on('console',lambda m,errs=errs: errs.append('console:'+m.text[:120]) if m.type=='error' else None)
                await pg.goto('http://localhost:8765'+u,wait_until='load')
                await pg.wait_for_timeout(400)
                ov=await pg.evaluate('''()=>{const w=document.documentElement.clientWidth;const bad=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>w+2&&r.width>0&&getComputedStyle(e).position!=='fixed'&&!e.closest('.tbl,.nav,.navlinks,.vid,.hscroll,[style*="overflow"]')}).slice(0,3).map(e=>e.tagName+'.'+e.className);return {sw:document.documentElement.scrollWidth,w,bad}}''')
                brokenimg=await pg.evaluate('''()=>[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&!i.src.includes('ytimg')&&i.loading!=='lazy').map(i=>i.src).slice(0,3)''')
                errs=[e for e in errs if 'googletagmanager' not in e and 'fonts.g' not in e and 'jsdelivr' not in e and 'ERR_' not in e]
                if errs or ov['sw']>ov['w']+1 or brokenimg:
                    out.append((name,u,errs[:3],ov if ov['sw']>ov['w']+1 else '',brokenimg))
                await pg.close()
            await ctx.close()
        await b.close()
        print('checked',len(pages),'pages x2')
        for o in out: print(o)
asyncio.run(main())
