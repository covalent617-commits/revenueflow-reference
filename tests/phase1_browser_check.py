from __future__ import annotations

import json
import re
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts" / "five-phase-consolidated"
ARTIFACTS.mkdir(parents=True, exist_ok=True)


def check_inline_javascript() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    scripts = re.findall(r"<script\b[^>]*>(.*?)</script>", html, re.DOTALL | re.IGNORECASE)
    inline = [script for script in scripts if script.strip()]
    if not inline:
        raise AssertionError("No inline JavaScript blocks found")
    for index, script in enumerate(inline, start=1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as handle:
            handle.write(script)
            path = Path(handle.name)
        try:
            subprocess.run(["node", "--check", str(path)], check=True, capture_output=True, text=True)
        finally:
            path.unlink(missing_ok=True)
    print(f"PASS: JavaScript syntax checked in {len(inline)} inline script block(s)")


def main() -> None:
    check_inline_javascript()
    errors: list[str] = []

    class QuietHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{server.server_port}"

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
            page.on("pageerror", lambda error: errors.append(str(error)))

            page.goto(f"{base_url}/#settings", wait_until="domcontentloaded")
            page.wait_for_selector("#appearanceTheme", timeout=15000)

            page.select_option("#appearanceTheme", "dark")
            page.wait_for_function("document.documentElement.dataset.theme === 'dark'")
            saved = page.evaluate("JSON.parse(localStorage.getItem('revenueflow-appearance'))")
            assert saved["theme"] == "dark", f"Dark preference not persisted: {saved}"

            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("#appearanceTheme", timeout=15000)
            assert page.locator("html").get_attribute("data-theme") == "dark", "Dark preference did not survive reload"

            page.select_option("#appearanceTheme", "system")
            page.emulate_media(color_scheme="dark")
            page.wait_for_function("document.documentElement.dataset.theme === 'dark'")
            page.emulate_media(color_scheme="light")
            page.wait_for_function("document.documentElement.dataset.theme === 'light'")

            page.select_option("#appearanceTheme", "light")
            page.wait_for_function("document.documentElement.dataset.theme === 'light'")
            light_saved = page.evaluate("JSON.parse(localStorage.getItem('revenueflow-appearance'))")
            assert light_saved["theme"] == "light", f"Light preference not persisted: {light_saved}"

            page.goto(f"{base_url}/#dashboard", wait_until="domcontentloaded")
            page.wait_for_selector("#content", timeout=15000)

            # Phase 2: shared shell, navigation, overlays and persistence.
            assert page.locator(".rf-skip-link").get_attribute("href") == "#mainContent"
            assert page.locator("#nav").get_attribute("aria-label") == "Primary navigation"
            assert page.locator("#mainContent").count() == 1
            page.locator('.navbtn[data-page="leads"]').click()
            assert page.locator('.navbtn[data-page="leads"]').get_attribute("aria-current") == "page"

            page.locator("#sidebarToggle").click()
            assert page.locator(".app").evaluate("(el) => el.classList.contains('sidebar-collapsed')")
            assert page.evaluate("localStorage.getItem('revenueflow-sidebar-collapsed')") == "true"
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("#content", timeout=15000)
            assert page.locator(".app").evaluate("(el) => el.classList.contains('sidebar-collapsed')")

            page.locator("#profileToggle").click()
            assert page.locator("#profileToggle").get_attribute("aria-expanded") == "true"
            page.keyboard.press("Escape")
            assert page.locator("#profileToggle").get_attribute("aria-expanded") == "false"

            page.locator("#notificationToggle").click()
            assert page.locator("#notificationToggle").get_attribute("aria-expanded") == "true"
            page.keyboard.press("Escape")
            assert page.locator("#notificationToggle").get_attribute("aria-expanded") == "false"

            page.locator("#sidebarToggle").click()
            assert not page.locator(".app").evaluate("(el) => el.classList.contains('sidebar-collapsed')")
            page.evaluate("localStorage.removeItem('revenueflow-sidebar-collapsed')")

            page.wait_for_timeout(500)
            assert page.locator("#content").inner_text().strip(), "Dashboard content did not render"
            page.screenshot(path=str(ARTIFACTS / "light-desktop.png"), full_page=True)

            page.evaluate("""() => {
              const p = JSON.parse(localStorage.getItem('revenueflow-appearance') || '{}');
              p.theme = 'dark';
              localStorage.setItem('revenueflow-appearance', JSON.stringify(p));
              document.documentElement.dataset.themePreference = 'dark';
              document.documentElement.dataset.theme = 'dark';
            }""")
            page.wait_for_timeout(250)
            page.screenshot(path=str(ARTIFACTS / "dark-desktop.png"), full_page=True)

            mobile = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
            mobile.on("pageerror", lambda error: errors.append(str(error)))
            mobile.goto(f"{base_url}/#dashboard", wait_until="domcontentloaded")
            mobile.wait_for_selector("#content", timeout=15000)
            mobile.locator("#mobileNavTrigger").click()
            assert mobile.locator(".sidebar").evaluate("(el) => el.classList.contains('mobile-open')")
            assert mobile.locator("#mobileNavTrigger").get_attribute("aria-expanded") == "true"
            mobile.locator('.sidebar .navbtn[data-page="leads"]').click()
            assert mobile.locator('.navbtn[data-page="leads"]').get_attribute("aria-current") == "page"
            assert not mobile.locator(".sidebar").evaluate("(el) => el.classList.contains('mobile-open')")

            mobile.wait_for_timeout(500)
            mobile.screenshot(path=str(ARTIFACTS / "light-mobile.png"), full_page=True)
            overflow = mobile.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
            assert not overflow, "Dashboard has horizontal page overflow at 390px"

            mobile.evaluate("""() => {
              const p = JSON.parse(localStorage.getItem('revenueflow-appearance') || '{}');
              p.theme = 'dark';
              localStorage.setItem('revenueflow-appearance', JSON.stringify(p));
              document.documentElement.dataset.themePreference = 'dark';
              document.documentElement.dataset.theme = 'dark';
            }""")
            mobile.wait_for_timeout(250)
            mobile.screenshot(path=str(ARTIFACTS / "dark-mobile.png"), full_page=True)

            # Phase 3: Executive Command, Leak Radar and RevenueFlow Intelligence.
            page.goto(f"{base_url}/#dashboard", wait_until="domcontentloaded")
            page.wait_for_selector(".rf-command-strip", timeout=15000)
            assert page.locator(".rf-command-metrics a").count() == 4
            assert page.locator(".rf-command-footer").inner_text().strip()

            page.locator('.navbtn[data-page="leak"]').click()
            page.wait_for_selector(".rf-leak-command", timeout=15000)
            assert page.locator(".rf-leak-steps > div").count() == 4
            assert page.locator(".tabs [data-leaktab]").count() == 3
            page.locator('[data-leaktab="Customer Intelligence"]').click()
            assert "Customer health" in page.locator("#content").inner_text()
            page.locator('[data-leaktab="Process Intelligence"]').click()
            assert "Process intelligence signals" in page.locator("#content").inner_text()
            page.locator('[data-leaktab="Sales Intelligence"]').click()

            page.locator('.navbtn[data-page="intelligence"]').click()
            page.wait_for_selector(".rf-intelligence-brief", timeout=15000)
            assert page.locator(".rf-intel-signal-grid article").count() == 3
            page.locator('[data-action="intel-tab"][data-tab="reasoning"]').click()
            assert "Reasoning Studio" in page.locator("#content").inner_text()
            page.locator('[data-action="intel-tab"][data-tab="overview"]').click()


            # Phase 4: connected CRM lifecycle and shared record workbench.
            page.locator('.navbtn[data-page="opportunities"]').click()
            page.wait_for_selector("[data-p4-workbench]", timeout=15000)
            assert page.locator(".rf-p4-lifecycle a").count() == 7
            assert page.locator("#rfP4Search").count() == 1
            page.locator("#rfP4Search").fill("Westlake")
            assert page.locator(".tablewrap tbody tr:visible").count() >= 1
            page.locator("#rfP4Search").fill("NoSuchRevenueFlowRecord")
            assert page.locator(".tablewrap tbody tr:visible").count() == 0
            assert page.locator("#rfP4Empty").is_visible()
            page.locator('[data-action="p4-clear-filter"]').click()
            assert page.locator(".tablewrap tbody tr:visible").count() >= 1
            assert page.locator("#rfP4Status option").count() >= 2

            for route in ["customers", "quotes", "projects", "invoices", "workflows", "settings"]:
                page.locator('.navbtn[data-page="' + route + '"]').click()
                page.wait_for_selector("[data-p4-workbench]", timeout=15000)
                assert page.locator("#rfP4Search").count() == 1
            page.locator('.navbtn[data-page="leads"]').click()
            page.wait_for_selector("[data-p4-workbench]", timeout=15000)
            page.locator("#rfP4Search").fill("Westlake")
            assert page.locator("#leadTable tbody tr:visible").count() >= 1

            mobile.goto(f"{base_url}/#customers", wait_until="domcontentloaded")
            mobile.wait_for_selector("[data-p4-workbench]", timeout=15000)
            assert mobile.locator(".rf-p4-lifecycle a").count() == 7
            p4_mobile_overflow = mobile.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
            assert not p4_mobile_overflow, "Phase 4 workbench has horizontal overflow at 390px"


            # Phase 5: premium finish, motion preferences and accessible controls.
            assert page.locator("#rfTopBrain").get_attribute("aria-label") == "Open RevenueFlow Intelligence"
            assert page.locator("#rfCompassLoader").count() in (0, 1)
            page.emulate_media(reduced_motion="reduce")
            reduced = page.evaluate("""() => {
              const brain = getComputedStyle(document.querySelector('.rf-brain-glyph')).animationName;
              const ring = document.querySelector('.rf-compass-loader__ring');
              return { brain, ring: ring ? getComputedStyle(ring).animationName : 'not-present' };
            }""")
            assert reduced["brain"] == "none", f"Brain motion ignores reduced-motion preference: {reduced}"
            assert reduced["ring"] in ("none", "not-present"), f"Compass motion ignores reduced-motion preference: {reduced}"
            page.emulate_media(reduced_motion="no-preference")
            page.locator("#rfTopBrain").focus()
            focus_visible = page.locator("#rfTopBrain").evaluate("(el) => getComputedStyle(el).outlineStyle !== 'none'")
            assert focus_visible, "Intelligence control lacks a visible keyboard focus outline"
            assert page.locator("#mainContent").get_attribute("tabindex") == "-1"
            contrast_tokens = page.evaluate("""() => {
              const s=getComputedStyle(document.documentElement);
              return ['--rf-color-canvas','--rf-color-surface','--rf-color-text','--rf-color-text-secondary','--rf-color-focus'].every(k=>s.getPropertyValue(k).trim().length>0);
            }""")
            assert contrast_tokens, "Required semantic visual tokens are missing"

            assert not errors, "Browser page errors: " + json.dumps(errors)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()

    print("PASS: Light, Dark and System theme preference, persistence and system-change behaviour")
    print("PASS: Phase 2 shell landmarks, active navigation, collapse persistence, profile/notification overlays and mobile drawer")
    print("PASS: Phase 3 Executive Command, Leak Radar domain tabs and Intelligence signal/reasoning surfaces")
    print("PASS: Phase 4 lifecycle navigation, visible-record search, status filtering, clear-filter, CRM workspace coverage and mobile overflow check")
    print("PASS: Phase 5 compass/Intelligence controls, reduced-motion, keyboard focus and semantic token smoke checks")
    print("PASS: Dashboard render and 390px mobile horizontal-overflow check")
    print("Screenshots written to artifacts/five-phase-consolidated/")


if __name__ == "__main__":
    main()
