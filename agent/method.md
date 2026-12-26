# Production method: the Roller Coaster video

STATUS: engine confirmed by comparing frames: Blender (EEVEE) with skill `3d-animation-latest`. Never use `3d-fast-animation`: the owner said its result is not good (26 Dec 2026).

Look, measured from the finished file: 1920x1080, 30 fps, 8:49, -14 LUFS; 124 cuts, median shot 3.8 s. Clean stylised 3D, side sun, soft shadows, motion blur on fast things, low hills and trees, rounded people, separate worlds for history and side stories. Navy title card, navy chapter tags with orange underline, labels with leader lines, stat cards top right. The part being explained turns orange or red. STEP 1/2/3 tags. Moments of danger go darker.

Reference: "How a Roller Coaster Actually Works (3D Animation)", Zernio post `6b2d1a0521c4e0f3e90c631c`, file `Roller_Coaster_Full.mp4`.

Known from its post:
- One subject followed around one ride, about 8 to 9 minutes, 10 chapters of 30 to 90 seconds.
- Order: a question that surprises (No engine?), the basic physics, the machine part by part along the ride, how it stays safe, one real accident (The Smiler, 2015) near three quarters, then the history (first roller coasters).
- Description: two-line hook as a question, one paragraph on what is followed, CHAPTERS, a line saying the 3D scenes are simplified, like and subscribe, 3 hashtags. 12 tags. Category 27 (Education), public, not made for kids.

## Quality rule (owner, 26 Dec 2026)

The aim is the best possible visuals. For every video, before building: search the internet for better tools, models, textures and 360 photos, install what helps and use it, without waiting for the owner to name one. Check the licence (free for commercial use), take it from its official source, test it on one frame against the current look, and keep it only if it is better. Never paid services, never keys in files.

Quality standard: the owner's "World Largest Telescope" video: real 360 photo light (Poly Haven HDRI), scanned surfaces and props, soft shadows. Built further in `videos/airport-scanner/`: `prep_stage.py` + `stage.py` stand a real 360 photo of a place around the scene, `fetch.py` gets the free files, RIFE makes the in-between frames.
