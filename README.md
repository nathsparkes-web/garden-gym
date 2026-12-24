# Garden Gym

Visualisation of the planned Okopod garden gym.

- `index.html`: the published page (pre-rendered views + floor plan). Self-contained.
- `scene.html`: the 3D source scene (three.js). Open it directly to orbit freely.
- `page.html`: template for `index.html`.
- `build.py`: renders every view of `scene.html` (day/dusk × warm/cool) and writes `index.html`.
  Run `python3 build.py` after changing the scene (needs Google Chrome, about a minute).
