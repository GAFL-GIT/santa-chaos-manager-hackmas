# Santa's Chaos Manager
Original Hack-mas 2026 candidate built Dec 28. A personal agent for constrained gift allocation: maximize households served, then priority, then minimize fictional spend. Ask "budget 40", "shortage craft", "explain" and see an evidence-linked revised plan. No purchases or external writes.
## Run
Python 3.10+, standard library only. `python -m unittest -v` and `python server.py` (port 8080). The browser uses a local synthetic fixture unless the operator configures `SANTA_BOX_FOLDER`.
## Real connector gate
On a **separate authorized Sprite**, upload the exact bundled manifest.json into a new dedicated synthetic Box folder. Restrict a separate Box connector to this Sprite name prefix. Fly grants Box read/write scope; the application only performs bounded reads. Set SANTA_BOX_FOLDER to that folder ID. Startup uses `sprite-env connectors find box`, fetches the exact fixture via gateway and rejects changes. Health must show mode live-box; run a plan and inspect coverage 3/3, spend 55/60 and no writes. Do not use the Deadline Guardian folder or Sprite. No credentials in source.
## Evidence
10 local tests pass, including real loopback HTTP/connector-contract tests (mock upstream). Live Box, public Sprite URL, actual UI device testing, social post and contest submission are pending. No live integration claim or paid operation. The snapshot is read at server startup, not on every public page visit.

## Landing page
Cinematic North Pole workshop, original generated image, snowfall, responsive hero, accessible reduced-motion settings, and interactive planning console.
Local Python and HTTP tests passed after the design change; visual browser testing remains pending.
