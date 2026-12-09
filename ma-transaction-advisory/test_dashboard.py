from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    for width,height in [(1440,900),(375,812)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
        page.goto((p/'dashboard.html').as_uri())
        for name in ('atlas','circuit','glacier'):
            page.locator('#project').select_option(name)
            assert page.locator('.metric').count()==8
            initial=page.locator('.metric').first.inner_text()
            page.locator('input[type=range]').first.fill('15')
            assert page.locator('.metric').first.inner_text()!=initial
            page.locator('#reset').click()
            assert page.locator('.metric').first.inner_text()==initial
            assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
        assert not errors,errors
        page.screenshot(path=str(p/f'dashboard_{width}.png'),full_page=True)
        print(f'Chromium {width}x{height}: 3 projects, slider and reset, no overflow or JS error')
        page.close()
    browser.close()
