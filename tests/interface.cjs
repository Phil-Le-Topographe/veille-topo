const {chromium} = require("playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs");
(async () => {
    const browser = await chromium.launch({channel: "msedge",headless:true});
    try {
        const page = await browser.newPage({viewport:{width:1366,height:850}});
        const errors = [];
        page.on("pageerror",err=>errors.push(err.message));
        await page.route("**/*",route=>{
            const url = new URL(route.request().url());
            if(url.hostname!=="localhost") return route.abort();
            return route.fulfill({path:url.pathname==="/"?"index.html":"veille.json"});
        });
        await page.addInitScript(()=>{
            Object.defineProperty(navigator,"clipboard",{value:{writeText: async t=>window.copied=t}});
        });
        await page.goto("https://localhost/");
        const rows=page.locator("article");
        await rows.first().waitFor({timeout:5000});
        assert.equal(await rows.count(),7);
        await page.click("#timeline-container > button");
        assert.equal(await rows.count(),24);
        assert.deepEqual(await page.locator(".axis-status").evaluateAll(es=>es.map(e=>e.dataset.axis)),
            "carto institution materiel gnss geodesie drone archeo dd ia".split(" "));
        assert.match(await page.locator('[data-axis=archeo]').innerText(),/erreur/);
        assert.match(await page.locator('[data-axis=ia]').innerText(),/Aucune actualité/);
        if (fs.existsSync(".audit")) await page.screenshot({path:".audit/desktop.png"});
        const first=rows.first(), link=await first.locator("a").getAttribute("href");
        const key="note_art_"+Buffer.from(link,"latin1").toString("base64").replace(/=/g,"");
        await page.evaluate(k=>localStorage.setItem(k,"2"),key);
        await page.reload();
        await rows.first().waitFor();
        assert.equal(await first.locator(".star-item.active").count(),2);
        await first.locator(".star-item").nth(3).click();
        await first.locator(".btn-copy-fiche").click();
        const title=await first.locator("a").innerText(),source=await first.locator("strong").innerText();
        assert.equal(await page.evaluate(()=>window.copied),`[VEILLE] [${source}] ${title} - Évaluation : ★★★★ - Lien : ${link}`);
        await page.click("#btn-copy-all");
        const copy=await page.evaluate(()=>window.copied);
        assert.ok(copy.includes("★★★★ (4/4)") && copy.includes(link));
        await page.click("#btn-toggle-theme");
        await page.click("#btn-refresh-cache");
        await first.waitFor();
        assert.equal(await first.locator(".star-item.active").count(),4);
        assert.equal(await page.locator("body.dark-theme").count(),1);
        await page.fill("#search-bar","nonexistent-zzzzqq");
        assert.equal(await rows.count(),0);
        await page.click("#btn-master-clear");
        await page.selectOption("#select-date-range","custom");
        await page.fill("#input-custom-date","2099-01-01");
        assert.equal(await rows.count(),0);
        await page.click("#btn-master-clear");
        await page.getByText("IGN Kiosque",{exact:true}).first().click();
        assert.match(await first.locator(".card-date").innerText(),/non renseignée/);
        await page.click("#btn-master-clear");
        for (const [width,height] of [[1366,850],[980,700],[768,1024],[390,844],[320,568],[844,390]]) {
            await page.setViewportSize({width,height});
            const bad=await page.evaluate(()=>[...document.querySelectorAll("header,main,.content-area,.content-control-bar,article,.sidebar-panel")].filter(e=>e.clientWidth && e.scrollWidth>e.clientWidth+1).map(e=>e.className));
            assert.deepEqual(bad,[],String(width)+bad);
            const a=await first.boundingBox(),b=await rows.nth(1).boundingBox();
            assert.ok(b.y>=a.y+a.height-1 && a.y<height);
            if(width===390 && fs.existsSync(".audit")) await page.screenshot({path:".audit/mobile.png"});
            if(width<960){
                await page.click("#toggle-axes");
                assert.equal(await page.locator(".category-label:visible").count(),9);
                await page.click("#toggle-axes");
            }
        }
        assert.deepEqual(errors,[]);
        console.log("OK interface, 6 formats, notes et copies");
    } finally {await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
