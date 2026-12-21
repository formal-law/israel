const {chromium}=require('playwright');
const assert=require('node:assert/strict');
async function check(browser, root){
  const page=await browser.newPage();
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
  await page.goto(root);
  await page.locator('.landing').waitFor();
  assert.equal(await page.locator('#results a').count(),1088);
  await page.fill('#find','השבת אבידה');
  await page.locator('#results a[href="#lost"]').click();
  await page.locator('article.rules').waitFor();
  const first=page.locator('a.predicate').first();
  const label=await first.getAttribute('title');
  const target=await first.getAttribute('href');
  await first.click();
  assert((await page.locator('dialog code').innerText()).includes(label));
  await page.locator('dialog a').last().click();
  await page.locator('#target').waitFor();
  assert(page.url().endsWith(target));
  await page.goto(root+'#lost?view=rules&rule=בעל_האבידה');
  await page.locator('#target .head').filter({hasText:'בעל האבידה'}).click();
  await page.locator('article.code #target').waitFor();
  assert((await page.locator('#target').innerText()).includes('הגדרה בעל_האבידה'));
  await page.goto(root+'#lost/2');
  await page.locator('article.text #target').waitFor();
  assert((await page.locator('#target').innerText()).includes('חובת המוצא'));
  await page.goto(root+'#lease');
  await page.locator('article.rules').waitFor();
  const old=await page.locator('#edition option').last().getAttribute('value');
  await page.selectOption('#edition',old);
  await page.waitForURL('**/*edition='+old);
  await page.locator('article.rules').waitFor();
  await page.reload();
  await page.locator('article.rules').waitFor();
  assert.equal(await page.inputValue('#edition'),old);
  await page.setViewportSize({width:390,height:800});
  await page.goto(root+'#il2000111');
  await page.locator('article.rules').waitFor();
  assert((await page.locator('.browse').first().innerText()).includes('2,575'));
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await page.locator('.browse a').first().click();
  await page.waitForURL('**/*p=2*');
  await page.goto(root+'#il2000289');
  await page.locator('.definition').filter({hasText:'חברת חוץ'}).first().waitFor();
  const company=page.locator('.definition').filter({hasText:'חברה ציבורית'}).first();
  assert.equal(await company.locator('li').count(),3);
  assert(!(await company.innerText()).includes('חב01'));
  await page.selectOption('#style','explicit');
  assert((await page.locator('article').innerText()).includes('חב01ציבורית'));
  await page.selectOption('#style','reading');
  await page.goto(root+'#il2000297');
  const operator=page.locator('.definition').filter({hasText:'״עוסק״'}).first();
  await operator.waitFor();
  assert.equal(await operator.locator('li').count(),3);
  await operator.locator('li').nth(1).locator('.predicate').click();
  assert((await page.locator('dialog code').innerText()).includes('מחזיק_או_שולט(א, ע)'));
  assert.equal(await page.locator('dialog li').count(),2);
  await page.locator('#close').click();
  await page.selectOption('#style','plain');
  assert.equal(await operator.locator('li').count(),3);
  await page.selectOption('#style','reading');
  await page.goto(root+'#il2000289?rule=חב01בעל_איגרת');
  const holder=page.locator('#target').filter({hasText:'בעל איגרת חוב'});
  await holder.waitFor();
  assert.equal(await holder.locator('li').count(),3);
  for(let i=0;i<3;i++){
    await holder.locator('li .predicate').nth(i).click();
    assert.equal(await page.locator('dialog li').count(),i+1);
    await page.locator('#close').click();
  }
  await page.goto(root+'#il2000285?rule=מאבטח');
  const guard=page.locator('#target').filter({hasText:'למעט'});
  await guard.waitFor();
  assert.equal(await guard.locator('.predicate').count(),4);
  await guard.locator('.predicate').filter({hasText:'שוטר'}).click();
  assert((await page.locator('dialog').innerText()).includes('מופיע בשלילה'));
  await page.locator('#close').click();
  await page.goto(root+'#il2000285?rule=תקרה_מוגדלת_מאתיים_אלף_לפני_הצמדה');
  const atomic=page.locator('#target .compound').filter({hasText:'חומרת ההפרה'});
  await atomic.waitFor();
  await page.locator('#highlight').click();
  assert((await atomic.evaluate(a=>getComputedStyle(a,'::after').content)).includes('נתון אחד'));
  await atomic.click();
  assert((await page.locator('dialog code').innerText()).includes('חומרה_או_נסיבות_מצדיקות'));
  await page.locator('dialog a').click();
  await page.locator('#target .uses summary').click();
  assert.equal(await page.locator('#target .uses code').innerText(),'חומרה_או_נסיבות_מצדיקות');
  await page.locator('.audit a').click();
  await page.locator('.audit p').waitFor();
  assert.equal(await page.locator('.inputs section:not(:has(.uses))').count(),0);
  const review=page.locator('.uses').filter({hasText:'חומרה_או_נסיבות_מצדיקות'});
  await review.locator('summary').click();
  await review.locator('a[href*="'+encodeURIComponent('תקרה_מוגדלת_מאתיים_אלף_לפני_הצמדה')+'"]').first().click();
  await atomic.waitFor();
  for(const [route,phrase] of [
    ['keepers?rule=תחולה','לא מתקיים אף אחד מאלה'],
    ['pledge?rule=נושה_נוסף_נדחה_עד_סילוק_קודמו','ובלבד שלא יתקיים אף אחד מאלה'],
    ['il2001197?rule=רשאי_להגיש_תביעה_נוספת','לפחות אחד מהתנאים הבאים אינו מתקיים']
  ]){
    await page.goto(root+'#'+route);
    const group=page.locator('#target').filter({hasText:phrase});
    await group.waitFor();
    await group.locator('.predicate').last().click();
    assert((await page.locator('dialog').innerText()).includes('מופיע בשלילה'));
    await page.locator('#close').click();
  }
  assert.deepEqual(errors,[]);
  console.log('Register, role inspection, source links, historical edition, mobile and pagination passed.');
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM});
  try{await check(browser,process.argv[2])}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
