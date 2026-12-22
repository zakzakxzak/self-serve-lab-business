"""Run with Python 3, Playwright and Chromium from the repository root."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os, re
from fractions import Fraction
from math import ceil
from shutil import which

with sync_playwright() as w:
    browser=w.chromium.launch(executable_path=which("chromium"))
    page=browser.new_page(viewport={"width":320,"height":740})
    outbound=[]
    page.on('request',lambda req:outbound.append(req.url))
    page.set_content(Path("seller.html").read_text())
    def result(k):
        return page.inner_text("#"+k)
    def cents(k):
        return int(re.sub(r"[^0-9-]", "", result(k)))
    def layout():
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    layout()
    assert [cents(k) for k in ("contribution","margin","breakEven","targetPrice")]==[853,3789,1524,2053]
    for k,v in [('price','0'),('discount','100'),('cost',''),('fee','75'),('shipping','-1'),('fixed','0.123')]:
        page.fill('#'+k,v)
        assert result('error') and result('targetPrice')=='—',k
        page.click('#example')
    page.fill('#price','2,50')
    assert cents('contribution')<0
    page.click('#reset')
    assert cents('contribution')==100
    for cost,fee,discount,target in [(10,0,0,0),(13.30,3,10,25),(8,2.9,15,35),(0.01,1,1,1),(95,0,99,99)]:
        for key,value in [('cost',cost),('fee',fee),('discount',discount),('target',target)]:
            page.fill('#'+key,str(value))
        for key,rate in [('breakEven',0),('targetPrice',target)]:
            fraction=lambda x:Fraction(str(x))/100
            expected=ceil(Fraction(str(cost))*100/((1-fraction(discount))*(1-fraction(fee)-fraction(rate))))
            assert cents(key)==expected,(key,expected,result(key))
        layout()
    assert not outbound
    browser.close()
print('Seller checks passed')
