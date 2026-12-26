# professor-bunny-reels

Finished Professor Bunny videos (1080x1920, 60 s) and their captions.

## Posting rules
Reels posted at the same minute lost their captions twice (5 of 13, then 11 of 20), so:
1. Never schedule two reels for the same minute. One minute apart kept all 10 captions on 2026-12-26 (Instagram and YouTube in the same post); use a longer gap when there is no rush.
2. Post one first and check its live caption before the rest go out.
3. After posting, run `python3 check_captions.py captions-21-40.md 21=REELCODE ...`. It reads the caption Instagram shows the public. Metricool's "Published" does not prove the caption is there.

The check needs `www.instagram.com` allowed; the cloud environment `professor-bunny-reels` has it.
