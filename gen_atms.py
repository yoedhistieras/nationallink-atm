#!/usr/bin/env python3
"""Generate photorealistic retail ATM product photos for the NationalLink page.
Reads Gemini key from ~/.gemini_key. Writes PNGs into ./images/.
"""
import json, os, sys, base64, urllib.request, urllib.error, pathlib

KEY_FILE = pathlib.Path.home() / ".gemini_key"
OUT = pathlib.Path(__file__).parent / "images"
OUT.mkdir(exist_ok=True)
MODEL = "gemini-2.5-flash-image"

def load_key():
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"].strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text().strip()
    sys.exit("No Gemini key found.")

STUDIO = ("Professional studio product photograph on a pure solid white background (#ffffff), "
          "soft even lighting and a soft contact shadow under the base. IMPORTANT framing: show "
          "the COMPLETE machine from the very top to the floor, fully inside the frame, centered, "
          "with generous empty white margin on all four sides (at least 15% padding). Do not crop "
          "or cut off any part of the machine, especially the base. Slight three-quarter front "
          "angle, sharp focus, high-end commercial e-commerce photography. No text, no logos, no "
          "branding, no people, no watermark.")

PROMPTS = {
    "atm-g2500": (
        "A compact modern freestanding retail countertop ATM cash machine, the size used in a "
        "convenience store or gas station. Dark charcoal/black metal body, a small bright color "
        "LCD screen near the top, a metal PIN-pad keypad with rubber buttons, function keys "
        "down the sides of the screen, a cash-dispensing slot below, a receipt slot and card "
        "reader, a small illuminated topper sign (blank, no text). Realistic brushed-metal and "
        "matte plastic textures. " + STUDIO
    ),
    "atm-halo2": (
        "A sleek modern retail ATM cash machine with a large 7-inch color touchscreen, slim "
        "glossy black and dark-grey body with subtle blue accent lighting, a stainless-steel "
        "keypad, illuminated card reader, cash dispenser slot, and a tall slim illuminated "
        "topper header (blank, no text). Contemporary premium design, freestanding floor model. "
        + STUDIO
    ),
    "atm-force": (
        "A premium tall freestanding retail ATM cash machine, full-height floor-standing unit "
        "with a large 15-inch vertical touchscreen, modern matte-black tower body with thin "
        "blue LED accent strips, stainless-steel security keypad, contactless tap reader, cash "
        "dispenser and receipt slots, heavy UL-rated safe base. High-traffic location machine. "
        + STUDIO
    ),
}

def generate(name, prompt, key):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        print(f"  x {name}: HTTP {e.code} {e.read().decode()[:300]}")
        return False
    for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        inline = part.get("inlineData") or part.get("inline_data")
        if inline and inline.get("data"):
            out = OUT / f"{name}.png"
            out.write_bytes(base64.b64decode(inline["data"]))
            print(f"  ok {name} -> {out} ({out.stat().st_size} bytes)")
            return True
    print(f"  x {name}: no image in response")
    return False

if __name__ == "__main__":
    key = load_key()
    ok = 0
    for n, p in PROMPTS.items():
        if generate(n, p, key):
            ok += 1
    print(f"Done: {ok}/{len(PROMPTS)}")
