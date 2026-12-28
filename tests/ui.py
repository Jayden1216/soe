# 화면과 새 기능 시험: python3 tests/ui.py (CHROME으로 크롬 경로 지정). '실패'가 없고 '오류 []'면 정상
import sys,os,asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8821','-d',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
G="run=loadRun(newRun());run.sp={};run.flags={tut:0,dok:1};run.day=5;weekSnap=JSON.stringify(run);enter();$('title').classList.add('hide');"
W="startDay(run);work();$('pan').classList.remove('down');busy=false;swordDone=()=>{window.__fin=(window.__fin||0)+1};"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    async def mk():
      pg=await (await b.new_context(viewport={'width':412,'height':915},has_touch=True)).new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)))
      await pg.route('**/rest/v1/**',lambda r:r.fulfill(status=201,body=''));await pg.add_init_script("window.__test=1;window.__fast=.05")
      await pg.goto('http://localhost:8821/index.html?track=0');await pg.wait_for_function("window.__E&&window.__E('!!(MAPA)')");await pg.evaluate("document.getElementById('gate').remove()");return pg
    ok=lambda n,v,x='':print('통과' if v else '실패',n,x)
    async def t1():
      pg=await mk();E=lambda s:pg.evaluate('s=>window.__E(s)',s)
      await E(G+W+"run.sw.gone=true;run.ring=true;run.off=0;run.hidden=[{v:900,base:20,bag:['X'],hits:3}];armT=performance.now()+60000;ui();1")
      for _ in range(5): await pg.mouse.click(206,835);await pg.keyboard.press(' ')
      ok('연타해도 주가 안 끝남',await pg.evaluate("!window.__fin")and await E("$('mod').classList.contains('hide')"))
      await E("armT=0;ui();1");await pg.click('#ham');ok('모자라면 확인 창',await pg.query_selector('#mod [data-r=b]')is not None)
      ok('뒤 화면 잠김',await E("$('pan').inert"))
      await pg.keyboard.press('Tab');await pg.keyboard.press('Tab');await pg.keyboard.press('Tab');await pg.keyboard.press('Tab');ok('초점이 창 안에 머묾',await E("$('mod').contains(document.activeElement)"))
      await pg.keyboard.press('Escape');await pg.wait_for_timeout(100);ok('Esc로 닫힘, 잠금 풀림',await E("$('mod').classList.contains('hide')&&!$('pan').inert"))
      await E("window.__a=modal('<h2>가</h2><button data-r=1>1</button>').then(v=>window.__va=v);window.__b=modal('<h2>나</h2><button data-r=2>2</button>').then(v=>window.__vb=v);1")
      await pg.click('#mod [data-r="2"]');ok('겹친 창이 되돌아옴',await pg.inner_text('#mod h2')=='가');await pg.click('#mod [data-r="1"]');await pg.wait_for_timeout(50);ok('두 창 모두 답을 받음',await pg.evaluate("__va=='1'&&__vb=='2'"))
      # 첫 화면으로
      await E(G+W+"dispose(run,'hide');ui();1");await pg.click('#bSet');await pg.click('#mod [data-r=home]');await pg.click('#mod [data-r="1"]');await pg.wait_for_timeout(900)
      ok('첫 화면으로, 주 시작 상태로 저장',await E("!run&&LS.get('save').day===5&&LS.get('save').hidden.length===0"))
      await pg.click('[data-a=cont]');await pg.wait_for_timeout(1500);ok('이어하기',await E("run&&run.day===5&&!busy"),await pg.inner_text('#day'));print('  오류',pg.errs)
    async def t2():
      pg=await mk();E=lambda s:pg.evaluate('s=>window.__E(s)',s)
      await E(G+W+"run.bet={k:'one',day:5,n:0,need:1,r:3,b0:0,done:false};run.sw.v=500;run.sw.hits=3;ui();1")
      await pg.click('#bS');ok('좋은 검 부수기 전 확인',await pg.query_selector('#mod [data-r="0"]')is not None);await pg.click('#mod [data-r="0"]')
      a=await E("run.shard");await pg.click('#bO');await E("ui();1");ok('내기 보상',await E("run.shard")==a+3 and await E("run.bet.done&&meta.bets===1"))
      # 첫 판 첫 파괴 보호
      await E(G+"run.day=1;run.flags.tut=1;"+W+"run.sw.bag=['X'];ui();doHit();1");await pg.wait_for_timeout(500)
      ok('첫 파괴는 버팀',await E("!run.sw.dead&&run.tutX===1"),await pg.inner_text('#coach'))
      await E("doHit();1");await pg.wait_for_timeout(400);ok('두 번째는 부러짐',await E("run.sw.dead"))
      await E("meta.ach={};meta.bw=12;meta.dex={7:9};LS.set('meta',meta);run=loadRun(newRun());run.sp={};run.day=30;run.best=5e5;enter();window.__f=finish('blade');1");await pg.wait_for_timeout(700)
      await pg.click('#mod [data-r=again]');await pg.wait_for_timeout(300);ok('바로 다시 하기, 공적 보상',await E("run.day===1&&run.shard===4+achBonus()&&achBonus()>=4"),await E("run.shard"))
      await E("OPT.big=true;OPT.calm=true;saveO();applyBig();1");ok('설정 저장',await pg.evaluate("JSON.parse(localStorage.soe_opt).big&&document.getElementById('app').className.includes('big')"))
      # 예전 저장 파일(새 값 없음)
      await E("run=loadRun({day:9,ch:{},bag:{G:5,B:1,K:2,D:1,X:1},lives:2,burn:[0],shard:5,items:{yeot:1},offered:200,hidden:[300],greed:1,gauge:0,fever:0,extra:0,aff:0,best:300,broken:2,flags:{dok:1}});meta={clue:{},fire:false,end:{},runs:2,dex:{},seen:{},room:0};"+W+"ui();1")
      ok('예전 저장 이어짐',await E("run.bet&&run.sw.v>0"));print('  오류',pg.errs)
    await t1();await t2();await b.close()
try: asyncio.run(main())
finally: srv.terminate()
