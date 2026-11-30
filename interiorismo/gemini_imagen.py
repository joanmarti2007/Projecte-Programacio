"""Edita o genera imágenes de interiorismo con la API de Gemini.

Uso:
  python3 gemini_imagen.py salida.png "prompt" ref1.jpg [ref2.jpg ...]

La clave la inyecta el proxy del entorno (cabecera x-goog-api-key), así que aquí
se envía un valor ficticio. Fuera de este entorno, exporta GEMINI_API_KEY.
"""
import base64
import json
import mimetypes
import os
import sys
import urllib.request

MODELO = os.environ.get("GEMINI_MODEL", "gemini-3-pro-image")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"


def main():
    salida, prompt, *refs = sys.argv[1:]
    partes = [{"text": prompt}]
    for r in refs:
        mime = mimetypes.guess_type(r)[0] or "image/jpeg"
        with open(r, "rb") as f:
            partes.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(f.read()).decode()}})
    cuerpo = {
        "contents": [{"parts": partes}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": os.environ.get("ASPECT", "4:3")},
        },
    }
    req = urllib.request.Request(
        URL, data=json.dumps(cuerpo).encode(), method="POST",
        headers={"Content-Type": "application/json",
                 "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected")})
    with urllib.request.urlopen(req, timeout=300) as resp:
        datos = json.load(resp)
    for cand in datos.get("candidates", []):
        for p in cand.get("content", {}).get("parts", []):
            blob = p.get("inline_data") or p.get("inlineData")
            if blob:
                with open(salida, "wb") as f:
                    f.write(base64.b64decode(blob["data"]))
                print("ok", salida)
                return
    print("Sin imagen en la respuesta:", json.dumps(datos)[:1500])
    sys.exit(1)


if __name__ == "__main__":
    main()
