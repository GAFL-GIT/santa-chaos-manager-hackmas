# Santa’s Chaos Manager

[Open the interactive demo](https://gafl-git.github.io/santa-chaos-manager-hackmas/) · [Verified Sprite run](https://github.com/GAFL-GIT/santa-chaos-manager-hackmas/actions/runs/52547450074)

Santa’s Chaos Manager reads a synthetic wish list through the Box connector on a Fly.io Sprite. It finds the allocation that reaches the most households, then prioritizes requests and minimizes spend as the budget or inventory changes.

## Try it in 30 seconds

1. Open the planner. The $60 budget covers three households for $55.
2. Select **Budget $40**. Two households receive gifts.
3. Select **Craft shortage**. This independent scenario resets the budget to $60. Reallocation covers all three households for $50.

The public page replays plans calculated from the same synthetic manifest as the live Box run. The build checks its source fingerprint. No Box credentials or personal files are served. The planner purchases nothing.

## Architecture

The private Python application runs on a Fly.io Sprite. GitHub Pages serves the interactive replay independently, so visitors can test the decisions without provider access. The public demo does not directly call the private service.

## Local development

Run `python -m unittest -q` and `python server.py` with Python 3.10 or newer. Open http://localhost:8080. Local mode uses the bundled fixture unless SANTA_BOX_FOLDER is configured on a Sprite with a Box connector. The dedicated folder must contain only the byte-identical manifest.json.

## Verification

The repository includes browser checks for 1440×900, 390×844 and 320×700. The published demo checks use a fresh Chromium context at each size.
