#!/usr/bin/env python3
"""Generate photorealistic small-business-owner portraits for testimonials.
Reads Gemini key from ~/.gemini_key. Writes square PNGs into ./images/.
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

BASE = ("Photorealistic square headshot portrait, friendly natural smile, looking at the "
        "camera, soft natural lighting, softly blurred background, high quality, candid and "
        "authentic, like a real customer photo. Centered face. No text, no watermark.")

PROMPTS = {
    "person-carlos": "A Hispanic man in his mid-30s with short dark curly hair and a short beard, wearing a yellow t-shirt, standing in his small convenience store. " + BASE,
    "person-asha":   "A South Asian woman in her early 30s with long dark wavy hair, wearing a patterned red and beige top, arms relaxed, inside her retail store. " + BASE,
    "person-mike":   "A friendly man in his mid-50s with grey hair, clean shaven, wearing a dark navy polo shirt, standing inside his bar and lounge. " + BASE,
    "person-tony":   "A Black man in his mid-50s with glasses and short grey hair, wearing a light blue collared shirt, standing outside his shop. " + BASE,
}

def generate(name, prompt, key):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        print(f"  x {name}: HTTP {e.code} {e.read().decode()[:200]}")
        return False
    for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        inline = part.get("inlineData") or part.get("inline_data")
        if inline and inline.get("data"):
            out = OUT / f"{name}.png"
            out.write_bytes(base64.b64decode(inline["data"]))
            print(f"  ok {name} -> {out} ({out.stat().st_size} bytes)")
            return True
    print(f"  x {name}: no image")
    return False

if __name__ == "__main__":
    key = load_key()
    ok = 0
    for n, p in PROMPTS.items():
        if generate(n, p, key): ok += 1
    print(f"Done: {ok}/{len(PROMPTS)}")
