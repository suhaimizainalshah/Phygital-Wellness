"""Bubble Wand: each wave, fed in as motion-sensor readings at 60 a second, must make its own kind of bubble; a finger wave works too;
tapping pops; it fits a phone screen; it is accessible. Run: pip install pytest playwright && python -m playwright install chromium && pytest -q tests"""
import functools, http.server, math, threading
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
AXE = next((p for p in (Path("/tmp/axe.js"), ROOT / "node_modules" / "axe-core" / "axe.min.js") if p.exists()), None)

@pytest.fixture(scope="module")
def url():
    h = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(ROOT))
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_address[1]}/index.html#bubble"; s.shutdown()

@pytest.fixture(scope="module")
def pw():
    with sync_playwright() as p:
        b = p.chromium.launch(); yield b; b.close()

# each wave as acceleration (m/s², gravity removed), sampled at 60 Hz
WAVES = {
    "ribbon": lambda t: (10 * math.sin(2 * math.pi * 2 * t), 0.5),
    "bob":    lambda t: (0.5, 10 * math.sin(2 * math.pi * 2 * t)),
    "swirl":  lambda t: (8 * math.cos(2 * math.pi * 1.5 * t), 8 * math.sin(2 * math.pi * 1.5 * t)),
    "foam":   lambda t: (20 * math.sin(2 * math.pi * 7 * t), 3 * math.sin(2 * math.pi * 6 * t)),
    "giant":  lambda t: (3 * math.sin(2 * math.pi * 0.6 * t), 0.3),
}

def page(pw, w=390, h=844):
    ctx = pw.new_context(viewport={"width": w, "height": h}, has_touch=False); p = ctx.new_page(); return ctx, p

def feed(p, wave, seconds=1.6, flip=1):
    p.evaluate("""([pts]) => new Promise(done => { let i = 0; const go = () => { if (i >= pts.length) return done();
        const [x, y] = pts[i++]; window.dispatchEvent(new DeviceMotionEvent('devicemotion', {acceleration: {x, y, z: 0}, accelerationIncludingGravity: {x, y, z: 9.8}, interval: 16}));
        setTimeout(go, 16); }; go(); })""", [[[WAVES[wave](i / 60)[0], flip * WAVES[wave](i / 60)[1]] for i in range(int(seconds * 60))]])

@pytest.mark.parametrize("wave", list(WAVES))
def test_each_wave_makes_its_own_bubbles(pw, url, wave):
    ctx, p = page(pw); p.goto(url); p.wait_for_selector("#motion"); p.click("#motion")
    feed(p, wave); p.wait_for_timeout(250)
    assert p.evaluate("window.__pw.bubbleStyle") == wave
    assert p.evaluate("window.__pw.bubbles().length") > 0
    ctx.close()

def test_circles_in_each_direction_give_different_colours(pw, url):
    ctx, p = page(pw); p.goto(url); p.click("#motion")
    feed(p, "swirl"); p.wait_for_timeout(250); d1 = p.evaluate("window.__pw.bubbleDir")
    feed(p, "swirl", flip=-1); p.wait_for_timeout(450); d2 = p.evaluate("window.__pw.bubbleDir")
    assert d1 == -d2 and d1 != 0
    ctx.close()

def test_a_slow_wave_grows_one_giant_bubble_that_floats_off_when_you_stop(pw, url):
    ctx, p = page(pw); p.goto(url); p.click("#motion")
    feed(p, "giant", seconds=2.5); r = p.evaluate("Math.max(...window.__pw.bubbles().map(b => b.r))")
    assert r > 40
    p.wait_for_timeout(1200)                                   # still: the giant bubble is released and floats up
    assert p.evaluate("window.__pw.bubbles().every(b => !b.fixed)")
    ctx.close()

def test_a_finger_or_mouse_wave_works_without_sensors(pw, url):
    ctx, p = page(pw); p.goto(url); p.wait_for_selector("#bwc")
    box = p.locator("#bwc").bounding_box(); cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    for i in range(70):                                        # side to side, quickly
        p.mouse.move(cx + 120 * math.sin(i / 70 * 2 * math.pi * 3), cy + 4 * math.sin(i)); p.wait_for_timeout(16)
    p.wait_for_timeout(250)
    assert p.evaluate("window.__pw.bubbleStyle") in ("ribbon", "cloud") and p.evaluate("window.__pw.bubbles().length") > 0
    ctx.close()

def test_tapping_a_bubble_pops_it_and_counts(pw, url):
    ctx, p = page(pw); p.goto(url); p.click("#motion"); feed(p, "bob", seconds=1.2)
    b = p.evaluate("(() => { const b = window.__pw.bubbles().slice(-1)[0]; return {x: b.x, y: b.y}; })()")
    box = p.locator("#bwc").bounding_box(); p.mouse.click(box["x"] + b["x"], box["y"] + b["y"])
    assert p.evaluate("window.__pw.popped") == 1 and p.inner_text("#pops") == "1"
    ctx.close()

@pytest.mark.parametrize("w,h", [(390, 844), (360, 740)])
def test_it_fits_a_phone_screen(pw, url, w, h):
    ctx, p = page(pw, w, h); p.goto(url); p.wait_for_selector("#bwc")
    assert p.evaluate("document.documentElement.scrollWidth") <= w
    assert p.locator("#motion").bounding_box()["y"] + 40 <= h
    ctx.close()

@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_it_is_accessible(pw, url, scheme):
    if not AXE: pytest.skip("axe-core not available")
    ctx = pw.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme); p = ctx.new_page(); p.goto(url); p.wait_for_selector("#bwc")
    p.add_script_tag(content=AXE.read_text())
    v = p.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.slice(0,2).map(n=>n.target.join(' ')).join(' | ')))")
    assert v == [], v
    ctx.close()

def test_the_home_screen_lists_seven_activities(pw, url):
    ctx, p = page(pw); p.goto(url.split("#")[0]); p.wait_for_selector(".tile")
    assert p.locator(".tile").count() == 7 and "Seven calm" in p.inner_text(".hero")
    ctx.close()
