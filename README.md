# Browprint

Phone face scan → brow shapes drawn to scale on your face → order custom stick-on stencils.

## What's here
- `app/` — the prototype web app (single page, runs fully on the phone).
  - `index.html` — the whole app: two-photo capture with checks, card/iris sizing, face-shape recommendation, try-on, hide-my-brows, shop, maker cut sheet (`#maker`).
  - `vision_bundle.js`, `wasm/`, `face_landmarker.txt` — Google MediaPipe face landmarker, self-hosted (model is base64 in the .txt).
  - `shop.html`, `shop.js`, `hero.html` — source fragments already merged into index.html.
- `tests/` — Playwright scripts used to test the flows (`two.py`, `erase2.py`, `live.py`, …).
- `finance/model.py` — Python check of the financial model (the live model is the Claude Sheet).

## Run locally
    cd app && python3 -m http.server 8765
    # open http://localhost:8765

## Next steps
- Host on HTTPS (Netlify) so the live "goes green" camera works.
- Payments (Stripe), order storage, and sending cut files to the cutter.
- Tune the photo-check thresholds and the face-shape cut-offs on real selfies.
