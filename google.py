from playwright.sync_api import sync_playwright
from datetime import datetime
import json

starttime = datetime.now()
with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False,
        args=[
            "--start-maximized",
            '--disable-blink-features=AutomationControlled',
            "--blink-settings=imagesEnabled=false",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--no-sandbox"
        ]
    )   
    context = browser.new_context(viewport={"width": 1366, "height": 768}   )
    page = context.new_page()


    image_url = "https://cdn.grofers.com/cdn-cgi/image/f=auto,fit=scale-down,q=70,metadata=none,w=270/layout-engine/2022-11/Slice-16.png"

    lens_url = f"https://lens.google.com/uploadbyurl?url={image_url}"
    page.goto(lens_url)
    page.wait_for_selector("//span[contains(text(),'Exact matches')]").click()
    page.wait_for_timeout(900)
    exactmatch = page.locator("//div[@id='rso']//a").all()
    # print(exactmatch) 
    print("---------exactmatch---------",len(exactmatch))
    page.wait_for_timeout(300)
    page.wait_for_selector("//span[contains(text(),'Visual matches')]").click()
    page.wait_for_timeout(600)
    visualmatch = page.locator("//div[@class='srKDX cvP2Ce']//a").all()
    print("--------visual-------",len(visualmatch))
    # print(visualmatch)

    exactmatchlist = []
    visualmatchlist = []
  
    for item in visualmatch:
        visualmatchlist.append(item.get_attribute('href'))
    
    data = {
        "exactmatch" : exactmatchlist,
        "visualmatch" : visualmatchlist
     }

    with open("output.json","w",encoding="utf-8") as f:
        json.dump(data,f)

    end = datetime.now()
    print("----------------------time---------------------",end - starttime)
    page.wait_for_timeout(1000)
    page.close()