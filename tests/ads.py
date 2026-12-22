# 가짜 광고·결제로 광고 세 자리, 횟수 제한, 구매, 뒤로 가기를 확인한다. 실행법은 CLAUDE.md
import sys,asyncio,subprocess,json
from playwright.async_api import async_playwright
import os,tempfile
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app/www')
SH=tempfile.mkdtemp();print('화면 저장:',SH)
srv=subprocess.Popen([sys.executable,'-m','http.server','8799','-d',D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    async def page(init=''):
      cx=await b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5)
      pg=await cx.new_page();pg.errs=[]
      pg.on('pageerror',lambda e:pg.errs.append(str(e)))
      await pg.route('**/rest/v1/**',lambda r:r.fulfill(status=201,body=''))
      await pg.add_init_script('window.__test=1;window.__fast=.05;'+init)
      await pg.goto('http://localhost:8799/');await pg.wait_for_timeout(1500)
      await pg.evaluate("document.getElementById('gate').remove()");return pg
    E=lambda pg,s:pg.evaluate('s=>window.__E(s)',s)
    # 1주차: 제안 없음 / 5주차: 되살리기
    pg=await page()
    setup="(()=>{run=loadRun(newRun());run.sp={};run.flags={tut:0,dok:1,seo:0};run.day=%d;startDay(run);enter();work();$('pan').classList.remove('down');run.sw.v=99999;run.sw.hits=3;run.sw.bag=['X'];run.items={};busy=false;ui();window.__p=doHit();return 1})()"
    async def modtxt(): return await pg.evaluate("document.getElementById('mod').innerText")
    await E(pg,setup%2);await pg.wait_for_timeout(1800);print('2주차 부러짐 창:',repr(await modtxt()))
    for i in range(3):
      await E(pg,setup.replace('run=loadRun(newRun())','var _a=run&&run.ad;run=loadRun(newRun());if(_a)run.ad=_a')%5);await pg.wait_for_timeout(1800)
      t=await modtxt();print('되살리기',i,repr(t))
      if i==0:
        await pg.screenshot(path=SH+'/1.png')
      if 'ad' and await pg.query_selector('#mod [data-r=ad]'):
        await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(1000)
        print('  결과',await E(pg,"JSON.stringify({dead:run.sw.dead,v:run.sw.v,sh:run.shard,broken:run.broken,ad:run.ad,busy})"))
    # 광고 중간에 닫기 → 보상 없음
    await E(pg,"run.ad={revive:0,cont:0,shard:0};1");await pg.evaluate("__M.ad='skip'")
    await E(pg,setup.replace('newRun())','newRun());run.ad={revive:0,cont:0,shard:0}')%5);await pg.wait_for_timeout(1800)
    await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(700);await pg.screenshot(path=SH+'/2.png')
    print('중간에 닫음:',await pg.evaluate("document.querySelector('.monov')?.innerText"));await pg.click('.monov button');await pg.wait_for_timeout(800)
    print('  결과',await E(pg,"JSON.stringify({dead:run.sw.dead,ad:run.ad,busy})"));await pg.evaluate("__M.ad='ok'")
    # 상점
    await E(pg,"run.shard=3;run.day=5;window.__p=shop();1");await pg.wait_for_timeout(400);await pg.screenshot(path=SH+'/3.png')
    await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(1000)
    print('상점:',await E(pg,"run.shard"),'버튼 남음?',bool(await pg.query_selector('#mod [data-r=ad]')));await pg.click('#mod [data-r=q]')
    # 광고 없음(못 불러옴)
    await pg.evaluate("__M.load='no'")
    await E(pg,"run.day=6;window.__p=shop();1");await pg.wait_for_timeout(400);await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(700);await pg.evaluate("document.querySelector('.monov')&&document.querySelector('.monov button').click()");await pg.wait_for_timeout(500)
    await pg.evaluate("document.querySelector('.monov')&&document.querySelector('.monov button').click()");await pg.wait_for_timeout(300)
    if await pg.query_selector('#mod [data-r=ad]'):
      await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(700);print('광고 못 불러옴:',await pg.evaluate("document.querySelector('.monov')?.innerText"));await pg.click('.monov button')
    await pg.wait_for_timeout(300);await pg.click('#mod [data-r=q]');await pg.evaluate("__M.load='ok'")
    # 뒤로 가기, 설정
    await pg.evaluate("SOE_BACK()");await pg.wait_for_timeout(200);await pg.screenshot(path=SH+'/4.png');await pg.evaluate("SOE_BACK()")
    print('뒤로 두 번:',await pg.evaluate("!!document.querySelector('.monov')"))
    await E(pg,"settings();1");await pg.wait_for_timeout(300);await pg.screenshot(path=SH+'/5.png')
    await pg.click('#trk');print('기록 끄기 저장:',await pg.evaluate("localStorage.soe_opt"));await pg.click('#mod [data-r=x]')
    print('오류',pg.errs)
    # 이번 주 다시 하기: 실제 dayLoop → gameOver
    pg=await page()
    await E(pg,"(()=>{run=loadRun(newRun());run.sp={};run.flags={tut:0,dok:1};run.day=7;run.lives=1;run.burn=[0,1];run.shard=9;run.ad={revive:1,cont:0,shard:0};LS.set('cp',Object.assign({},run,{day:11}));enter();window.__p=dayLoop();return 1})()")
    await pg.wait_for_timeout(1500);await E(pg,"run.shard=77;run.burn.push(2);run.lives=0;window.__g=gameOver();1")
    for _ in range(60):
      await pg.wait_for_timeout(300)
      if await pg.query_selector('#mod [data-r=ad]'):break
      await pg.evaluate("document.getElementById('dlg').click()")
    await pg.screenshot(path=SH+'/6.png');print('게임 오버:',repr(await pg.evaluate("document.getElementById('mod').innerText")))
    await pg.evaluate("__M.buy='cancel'");await pg.click('#mod [data-r=buy]');await pg.wait_for_timeout(400);print('결제 취소 뒤 창 유지:',bool(await pg.query_selector('#mod [data-r=buy]')))
    await pg.evaluate("__M.buy=''");await pg.click('#mod [data-r=buy]');await pg.wait_for_timeout(400);print('구매:',await pg.evaluate("document.querySelector('.monov')?.innerText"));await pg.click('.monov button');await pg.wait_for_timeout(1500)
    print('다시 시작:',await E(pg,"JSON.stringify({day:run.day,lives:run.lives,burn:run.burn,shard:run.shard,ad:run.ad})"),await pg.evaluate("localStorage.soe_noads"))
    await pg.screenshot(path=SH+'/7.png')
    # 구매자 상점: 광고 문구 없음
    await E(pg,"$('mod').classList.add('hide');window.__p=shop();1");await pg.wait_for_timeout(300);print('구매자 버튼:',await pg.evaluate("document.querySelector('#mod [data-r=ad]').innerText"),await pg.evaluate("__M.calls.filter(x=>x=='show').length"))
    print('오류',pg.errs)
    pg=await page("window.__M={ad:'ok',load:'no',owned:false,calls:[]};")
    await E(pg,"run=loadRun(newRun());run.day=6;run.shard=3;enter();window.__p=shop();1");await pg.wait_for_timeout(400)
    await pg.click('#mod [data-r=ad]');await pg.wait_for_timeout(700)
    print('못 불러옴:',await pg.evaluate("document.querySelector('.monov')?.innerText"));await pg.click('.monov button');await pg.wait_for_timeout(300)
    print('쇳조각',await E(pg,'run.shard'),'다시 누를 수 있음',bool(await pg.query_selector('#mod [data-r=ad]')),pg.errs)
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
