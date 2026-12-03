# Kindred Space Finds — content plan

Publishing runs on GitHub, no laptop needed: the scheduled Claude task writes each row as a draft in
drafts/<slug>/ a few days ahead (status `drafted`), and the "Publish ready drafts to WordPress"
workflow (.github/workflows/publish.yml, daily 08:23 Saigon) builds the images and publishes one due
draft per day using the WP_APP_PASSWORD secret. Pinterest picks new posts up from the category RSS feeds.
Dates are Asia/Saigon. Before writing, always search the site for a near-duplicate post; tighten
the title or angle (or swap the row) if one exists.

## How posts are built (match post 1346 /pet-food-storage/)

- Raw HTML inside `<!-- wp:html -->`: `div.ksf.ksf-article` with `p.intro`, `p.ksf-meta` (By Avery Linden · Updated <Month Year> · <Category>),
  hero `figure` (1400px wide JPG, Unsplash credit in figcaption), `div.ksf-summary`, numbered `h2` steps, `div.ksf-table`,
  `div.ksf-callout` worked example, affiliate disclosure `p.ksf-source`, Amazon-search callout (tag `shoppingd0151-20`,
  rel="sponsored nofollow noopener"), `div.ksf-checklist`, `details.ksf-faq` x3-4, Sources `p.ksf-source`.
  After the article div: `figure.ksf-pinsave` (pin image + data-pin-description), then `section.ksf.ksf-more` with 3 related posts.
  Then `<!-- /wp:html -->` and `<!-- wp:block {"ref":103} /-->`.
- Pin image 1000x1500 JPG: photo top 0-881, cream #F5F1E6 panel, rust kicker caps 26px, title Georgia bold 70px #1E3A2F
  (two lines), grey 30px subtitle, footer bar #203A31 from y=1376 with "K" logo tile + kindredspacefinds.com.
  scripts/publish.py builds it with Pillow (fonts/ Gelasio + Arimo) and uploads it as JPG.
- Set featured_media to the hero, Yoast focus keyword + meta description, excerpt, categories.
- For hands-on fixes from a live chat: WordPress admin is logged in on the laptop Chrome profile of Google account a16cuong2025.

| # | Date | Category (WP id) | Title | Status | URL | Notes |
|---|------|------------------|-------|--------|-----|-------|
| 1 | 2026-11-24 | Kids & Pets (15) + Kitchen & Pantry (7) | Pet Food Storage: 7 Ways to Keep Kibble Fresh, Bug-Free and Off the Kitchen Floor | published | https://kindredspacefinds.com/pet-food-storage/ | post 1346 |
| 2 | 2026-11-26 | Kids & Pets (15) + Laundry & Cleaning (13) | Pet Hair Everywhere? A 15-Minute Daily Routine and the Tools That Actually Pick It Up | published | https://kindredspacefinds.com/pet-hair-removal/ | post 1366 (drafts/pet-hair-removal) |
| 3 | 2026-11-28 | Meal Prep & Recipes (18) | How to Store Christmas Cookies: Which Kinds Stay Fresh, Which Freeze and How Long Each Lasts | published | https://kindredspacefinds.com/how-to-store-christmas-cookies/ | post 1417; drafts/how-to-store-christmas-cookies; replaces Holiday Baking Pantry (duplicate of organize-baking-supplies) |
| 4 | 2026-11-30 | Kids & Pets (15) | Litter Box Hideaway Ideas: 9 Spots That Cut the Smell (and the Ones Cats Refuse to Use) | published | https://kindredspacefinds.com/litter-box-hideaway-ideas/ | post 1459; drafts/litter-box-hideaway-ideas |
| 5 | 2026-12-02 | Kitchen & Pantry (7) | Spice Cabinet Organization: 6 Setups That Fit Your Cabinet, Plus How Long Spices Really Last | published | https://kindredspacefinds.com/spice-cabinet-organization/ | post 1465; drafts/spice-cabinet-organization; cabinet angle only (site has spice-drawer-organization and best-spice-drawer-inserts), links spice-drawer-organization |
| 6 | 2026-12-04 | Kids & Pets (15) | Dog Entryway Station: One Wall for Leashes, Coats, Treats and Muddy Paws | drafted | | drafts/dog-entryway-station; dog angle only (site has small-entryway-storage, winter-boot-storage), links both |
| 7 | 2026-12-06 | Meal Prep & Recipes (18) | Holiday Cheese Board Prep: What to Buy Ahead, How Long Each Cheese Keeps and How to Wrap the Leftovers | drafted | | drafts/holiday-cheese-board-prep; replaces Under-Sink Kitchen Cabinet (duplicate of kitchen-sink-cabinet-organization, found 2026-11-29) |
| 8 | 2026-12-08 | Kids & Pets (15) | Pet Toy Storage: 8 Bins and Baskets Sized for Chews, Plush Toys and Balls | planned | | link toy-rotation, avoid overlap |
| 9 | 2026-12-10 | Laundry & Cleaning (13) | How to Clean an Oven Before Holiday Baking: Self-Clean, Baking Soda or Steam, Matched to Your Oven | planned | |  |
| 10 | 2026-12-12 | Meal Prep & Recipes (18) | Make-Ahead Cinnamon Rolls for Christmas Morning: Overnight in the Fridge or Frozen Unbaked, Then Bake | planned | | link make-ahead-christmas-breakfast |
| 11 | 2026-12-14 | Kids & Pets (15) | Holiday Pet Safety: 10 Christmas Foods, Plants and Decorations to Keep Out of Reach | planned | | vet/ASPCA sources only |
| 12 | 2026-12-16 | Kitchen & Pantry (7) | Sheet Pan and Bakeware Storage: 9 Ways to File Pans, Cooling Racks and Muffin Tins Upright | planned | | bakeware angle only, avoid overlap with pots-and-pans-storage |
| 13 | 2026-12-18 | Meal Prep & Recipes (18) | Christmas Eve Dinner You Can Prep Ahead: 3 Mains, What to Do 2 Days Early and How Long Each Keeps | planned | | mains only (appetizers and mashed potatoes already covered) |
| 14 | 2026-12-20 | Kids & Pets (15) | Holiday Guests and Pets: Set Up a Quiet Room, a Feeding Spot and House Rules in One Afternoon | planned | | link make-room-for-holiday-guests |
| 15 | 2026-12-22 | Meal Prep & Recipes (18) | Christmas Dinner Timeline: A 3-Day Countdown From Shopping to Carving (With Fridge Space Planned) | planned | | check against holiday-guide page |
| 16 | 2026-12-24 | Laundry & Cleaning (13) | Christmas Morning Cleanup: Sort Wrapping, Boxes and Ribbon in 15 Minutes (What to Recycle, What to Save) | planned | | link declutter-after-christmas, gift-wrap-storage-ideas |
| 17 | 2026-12-26 | Meal Prep & Recipes (18) | How to Store Leftover Ham: Fridge and Freezer Times, Slicing Before Freezing and 4 Ways to Use It Up | planned | | USDA/FSIS times exactly as given |
| 18 | 2026-12-28 | Kitchen & Pantry (7) | Small Kitchen Appliance Storage: 10 Homes for the Mixer, Air Fryer and Instant Pot, by How Often You Use Them | planned | | appliance angle, not counters (kitchen-counter-organization exists) |
| 19 | 2026-12-30 | Meal Prep & Recipes (18) | How to Store Leftover Christmas Candy and Chocolate: Which Keeps, Which Freezes and How Long Each Lasts | planned | |  |
| 20 | 2027-01-01 | Meal Prep & Recipes (18) | Meal Prep Chicken Breasts: 3 Ways to Cook a Batch and How Many Days Each Keeps | planned | | 165°F and fridge days from USDA |
| 21 | 2027-01-03 | Meal Prep & Recipes (18) | 5 Freezer Smoothie Packs: Bag a Week of Breakfasts on Sunday, Blend Straight From Frozen | planned | |  |
| 22 | 2027-01-05 | Kitchen & Pantry (7) | Food Storage Container Drawer: Match Lids to Bases and Cut the Pile in Half | planned | | organizing angle, not picks (best-food-storage-containers exists) |
| 23 | 2027-01-07 | Kids & Pets (15) | Pet First-Aid Kit: What to Pack, Where to Keep It and When to Restock | planned | | AVMA/vet school sources |
| 24 | 2027-01-09 | Meal Prep & Recipes (18) | Batch-Cooked Rice and Grains: Cool Fast, Store Safely and Reheat for 4 Days of Weeknight Bowls | planned | | food-safety numbers exactly as source gives |
| 25 | 2027-01-11 | Laundry & Cleaning (13) | How to Clean a Coffee Maker: Descale by Machine Type and How Often Hard Water Needs It | planned | |  |
| 26 | 2027-01-13 | Kitchen & Pantry (7) | Small Kitchen With No Pantry: 10 Places to Store Food That Keep It Cool and Dry | planned | | no-pantry angle, link small-pantry-organization |
| 27 | 2027-01-14 | Living Room & Bedroom (14) | Valentine's Decor on a Budget: 12 Dollar-Store Ideas That Don't Look Cheap | planned | | |

Dropped on 2026-11-24 because the site already covers them: Christmas decoration storage
(best-christmas-ornament-storage, how-to-store-christmas-lights, how-to-store-wreaths-and-garland),
gift wrap station (best-gift-wrap-organizers), holiday guest room (make-room-for-holiday-guests),
after-Christmas declutter (declutter-after-christmas).

## Care log

- 2026-11-24: Published /pet-food-storage/ (post 1346, media 1344 hero, 1345 pin). Checked live page: hero, pin, table, FAQ, related cards render. Rewrote plan to drop 4 duplicate seasonal titles and add kitchen/food titles. Pinterest RSS auto-publish now has 3 feeds: meal-prep-recipes → "Easy Meal Prep & Freezer Recipes", kitchen-pantry → "Kitchen & Pantry Organization", kids-pets → new board "Pet & Kid-Friendly Home Ideas" (created and saved with user OK).
- 2026-11-24 (later run): Not published — Claude in Chrome / laptop was not reachable from this cloud run (no desktop bridge). Next planned row stays `planned` for the next run.
- 2026-11-25: No new draft written. Row 3 (Holiday Baking Pantry, due 2026-11-28) needs research, a site duplicate check and an Unsplash photo, but this cloud run had no web page access (kindredspacefinds.com, unsplash.com and source sites blocked by the egress proxy; WebFetch permission prompts timed out). Not written from memory to avoid unsourced claims; row stays `planned` for the next run (must be drafted by 2026-11-27). Publish workflow: 2026-11-25 scheduled run OK (nothing due); dry run of pet-hair-removal OK, images build, no missing placeholders, goes live 2026-11-26 08:23. 7 rows still `planned`, no new titles needed.
- 2026-11-27: No drafts written again. Rows 3 (Holiday Baking Pantry, due 11-28) and 4 (Litter Box Hideaway, due 11-30) are in the 4-day window, but WebFetch permission prompts for kindredspacefinds.com timed out in this unattended run (shell egress to the site and unsplash.com also blocked), so no duplicate check, source reading or Unsplash photo was possible; WebSearch returns titles only. Not written from memory. Row 3 will miss 11-28. Publish workflow: 11-26 scheduled run published pet-hair-removal (post 1366, media 1364 hero, 1365 pin) per run log; row 2 marked published. Live page not re-checked (no page access). 11-27 run OK, nothing due. 7 rows still `planned`, no new titles needed.
- 2026-11-28 (live chat): Found that the other Claude account schedules 1 clean pin per post with Pinterest's own scheduler (method pin_scheduling, 15 queued). The kitchen-pantry and kids-pets RSS feeds added on 11-24 were creating 2-26 duplicate pins per post (feed_crawler): both feeds removed, 94 duplicate pins deleted, one 1000x1500 pin kept per post that had no scheduled pin. Meal-prep RSS feed left as it was (pre-existing). Unattended runs cannot use WebFetch, so drafts are written in live chats: wrote how-to-store-christmas-cookies (11-28) and litter-box-hideaway-ideas (11-30).
- 2026-11-29: WebFetch worked for kindredspacefinds.com, unsplash.com, mccormick.com, americastestkitchen.com and healthline.com (other source sites timed out on permission). Drafted spice-cabinet-organization (12-02; cabinet angle, photo 1580116270858-8a0d62b15426 by Heather McKean). Row 7 swapped: Under-Sink Kitchen duplicated kitchen-sink-cabinet-organization, now Holiday Cheese Board Prep. Care: how-to-store-christmas-cookies live (post 1417) via 11-28 run; title, hero, pin, 5-row table, 4 FAQ and 3 related links present, related links load (200). Note: no in-body internal links on that post, only the Keep reading cards. 11-29 run OK (nothing due). litter-box-hideaway-ideas due 11-30. 4 rows still `planned` (gap from 12-08 to 01-14).
- 2026-11-29 (live chat, user OK "lên lịch đi"): filled the 12-08 to 01-14 gap with 18 new `planned` rows every 2 days (12-10 to 01-13), checked against the full site post list; Valentine's row renumbered 27.
- 2026-12-01: No draft written. Row 6 (Dog Entryway Station, due 12-04) is in the 4-day window, but WebFetch permission prompts timed out again in this unattended run (kindredspacefinds.com REST API; shell egress to the site blocked; WebSearch returns unrelated titles only), so no duplicate check, source reading or Unsplash photo. Not written from memory; row stays `planned` and must be drafted by 12-03. Care: 11-30 run published litter-box-hideaway-ideas (post 1459, media 1457 hero, 1458 pin) per run log; row 4 marked published; live page not re-checked (no page access). 12-01 run OK, nothing due. Dry run of spice-cabinet-organization OK (hero 1400x933, pin 1000x1500, no missing placeholders), goes live 12-02 08:23. 21 rows still `planned`, no new titles needed.
- 2026-12-03: No drafts written. Rows 6 (Dog Entryway Station, due 12-04) and 7 (Holiday Cheese Board Prep, due 12-06) are in the 4-day window, but WebFetch permission prompts timed out again in this unattended run (kindredspacefinds.com REST API; shell egress to the site and unsplash.com blocked; WebSearch returns titles only), so no duplicate check, source reading or Unsplash photo. Not written from memory; row 6 will miss 12-04 unless drafted in a live chat. Care: 12-02 run published spice-cabinet-organization (post 1465, media 1463 hero, 1464 pin) per run log; row 5 marked published; live page not re-checked (no page access). 12-03 run OK, nothing due. 21 rows still `planned`, no new titles needed.
- 2026-12-03 (live chat, user OK "vào đi" + chose GitHub Actions): WebFetch prompts kept timing out, so added read-only workflow fetch-pages.yml (scripts/fetch_pages.py; prints page text to the run log, no secrets). Site REST API, ASPCA, AKC, VCA, culture load from Actions; FSIS, foodsafety.gov, Clemson, AVMA and unsplash.com return 403/401 there (those were read via WebFetch once approved). Drafted dog-entryway-station (12-04; photo 1724102003161-bef33d3388e7 by Bethany Ellis @rainbows_snaps) and holiday-cheese-board-prep (12-06; photo 1773754109448-13d2af138059 by phoebe lynch @siorraidh). No near-duplicates found. Care: spice-cabinet-organization live page loads with title, hero, summary, sources and Keep reading cards.
