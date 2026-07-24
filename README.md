# danslab-video

The landing/gallery site for the **DansLab** documentary series — nine films about a company built by machines, directed by one human, told in the open.

- Single static page (`index.html`) — no build step. Deploys as-is on Vercel.
- Episodes are embedded from **YouTube**. To wire a video up, put its 11-character YouTube id in the `yt:` field for that episode in the `EPISODES` array in `index.html`. Empty `yt` shows a "Coming soon" card.

## Deploy (Vercel)
Import this repo in Vercel (Add New → Project), name the project **danslab-video**, Deploy. → `danslab-video.vercel.app`. Every push auto-deploys.

## Add an episode video
In `index.html`, find the episode in `EPISODES` and set `yt:'VIDEO_ID'` (the part after `watch?v=`). Commit + push → live.
