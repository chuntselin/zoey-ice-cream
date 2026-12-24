import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    c=p.chromium.launch().new_context();g=c.new_page();u="http://localhost:8123/index.html";g.goto(u);time.sleep(.8)
    S=lambda:(g.evaluate("__g.s.done"),g.evaluate("localStorage.getItem('zoey.save')"))
    g.evaluate("__g.done=7;__g.enter('make',7)");time.sleep(1);g.goto("about:blank");g.goto(u);time.sleep(1);print('A real play, leave, return:',S())
    g.reload();time.sleep(1);print('B reload:',S())
    h=c.new_page();h.goto(u);time.sleep(.8);h.evaluate("__g.done=9;__g.enter('make',9)");time.sleep(.6);h.close()
    print('C second tab got further:',S());g.reload();time.sleep(1);print('D old tab reloaded:',S())
