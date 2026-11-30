# News-image 29 Nov 2026 — research pack for round 1 build

Prepared: Mon 30 Nov 2026 ~09:45 WIB by research subagent.
Format: round 1 of news-image-20261129 — 36 stories, selective + strict date:
3 leads + 12 mediums + 21 ALSO, numbered world map, UTC timeline, stat
band, DATE CHECK footer, status chips + HOW SURE legend, drawn
illustrations (NOT photos). Uniform 3-lead grid — NO hero panel.
Baseline: 36-selective + strict-date (news26 round 3 dev 0.9801, news28
round 1 dev 0.9754, round 2 dev 0.9839). Entries close Tue 1 Dec 2026
07:00 WIB. Scheduled round-1 build: Mon 30 Nov 07:46 WIB (cron
news29-round1-build) — this research was completed after that slot;
build on receipt.

## Setup state
- Repo: ~/workspace/makefun/news-image-20261129 (does NOT exist yet —
  create with makefun init, then copy template files from
  ~/workspace/makefun/news-image-20261128: draw_page.py, main.py,
  map_land.json, LICENSE, fonts/).
- Kit: ~/workspace/makefun/news-image-20261128-kit/ (reusable).
- The resuming builder must replace ALL data (LEADS, MEDIUMS, ALSO,
  REGIONS, FIELDS, STATS, TIMELINE, DATE_CHECK) with the 36-story data
  below.
- AUTHORSHIP WARNING (from news28 round 1): copying draw_page.py
  from the previous day's entry tripped the authorship gate —
  authorship scored 15.8% vs a 30% threshold. The builder should
  restructure/rewrite the layout code genuinely for this entry, not
  copy the 28 Nov file verbatim with only data swapped.
- Gavin's explicit go-ahead is needed to process the entry files
  (execution-risk check pattern, same as 27/28 Nov: "Iya bole").
  Once given: edit draw_page.py data, render entry.png, verify with
  main.py, show Gavin the image before asking to submit.

## LEADS (3) — all first reported Sun 29 Nov 2026
1. MADRID, Spain — PP+Vox win majority; Sánchez concedes.
   PP 134 seats, Vox 52, PSOE 116; combined PP+Vox+UPN = 186 of 350
   (176 needed for a majority). Turnout ~79–80%, highest since 1982 /
   a record. Sánchez called it a "sad night". Feijóo to become PM; Vox
   enters national government for the first time since Franco.
   Status: OFFICIAL. Pin (-3.70, 40.42). Badge "186 SEATS". Art: new —
   ballot box + parliament, or reuse art_vote.
   Source: Reuters (https://www.reuters.com/world/europe/spains-pm-sanchez-concedes-defeat-election-efe-reports-2026-11-29/), WSJ, CNN, The Times.
2. ISLAMABAD/JEDDAH — Pakistan sends troops to Saudi Arabia.
   Pakistan's military announced Sunday it will send troops to help
   strengthen Saudi Arabia's defences against Houthi attacks — first
   deployment under the Mecca Joint Defense Agreement (signed 7 Aug
   2026 with Turkey). Troop numbers undisclosed. Houthis struck Jeddah
   port, gas and military sites; coalition downed 3 cruise missiles +
   a drone and hit Ras Isa.
   Status: OFFICIAL (announced by Pakistan military). Pin (73.06,
   33.72). Badge "TROOPS SENT". Art: new — soldiers + Saudi flag, or
   reuse art_riyadh.
   Source: AP via lapost.com, Reuters (published 08:58 UTC).
3. STRAIT OF HORMUZ — Iran says two tankers hit mines.
   IRGC Navy statement Sunday morning: one supertanker carrying 2M+
   barrels of crude hit a mine north of Oman's Khasab port and exploded;
   a second hit a mine exiting the strait. A third tanker incident was
   reported at 11pm local. US rejected Iran's claims; not independently
   verified; vessels unnamed.
   Status: REPORTED (unverified). Pin (56.27, 26.57).
   Badge "2 TANKERS HIT". Art: reuse art_hormuz.
   Source: Tasnim (http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz), Reuters.

## MEDIUMS (12)
4. KYIV — Russia says 1,017 Ukrainian drones downed overnight.
   Russian MoD, Sunday 29 Nov. Second straight night over 1,000
   (1,246 the night before). 542 drones headed for Moscow region
   17:00 Sat–07:00 Sun; 105 downed on approach. Ukraine launched 140
   drones, 101 downed/suppressed. At least 4 killed in attacks on
   both sides. REPORTED. Pin (30.52, 50.45). Chip "1,017 DOWNED".
   Art: reuse art_riyadh (night skyline + streaks).
   Source: AP, Fox News (Fana News published 08:30 UTC).
5. BERN — Swiss voters ease arms exports, ban loud fireworks.
   Referendums Sunday 29 Nov. War Materiel Act amendment passed 54.3%
   — exports to 36 partner countries even if at war (Ukraine still
   excluded). Fireworks ban 59.8% (all cantons). VAT pension hike
   rejected 55.2%; marriage-tax reform rejected 58.9%; turnout 48%.
   OFFICIAL. Pin (7.45, 46.95). Chip "54.3% YES". Art: reuse art_vote.
   Source: Reuters, swissinfo/thegenevatimes.ch.
6. JERUSALEM — Eisenkot ends unity talks with Netanyahu.
   Two-hour meeting Sunday morning; no agreement, no further meetings
   planned. Netanyahu had offered rotation with Eisenkot first.
   Eisenkot (48-seat bloc) heading to minority government; deadline
   6 Dec, possible extension to 20 Dec; Netanyahu bloc 53 of 120.
   REPORTED. Pin (35.21, 31.77). Chip "TALKS COLLAPSE". Art: new —
   parliament + broken table, or reuse art_g20.
   Source: AP, CNN.
7. GAZA — Israel approves pilot deployment of Gaza stabilization force.
   Israeli cabinet Sunday 29 Nov: an "initial pilot" of the
   International Stabilization Force, one mission: disarming Hamas.
   Morocco, Kosovo, Albania, Kazakhstan, Uganda committed; pilot zone
   Rafah; size/timetable unspecified. OFFICIAL (cabinet). Pin (34.47,
   31.50). Chip "ISF PILOT". Art: reuse art_collapse or new —
   peacekeepers.
   Source: Reuters (https://www.reuters.com/world/middle-east/israel-says-it-will-allow-an-initial-pilot-international-stabilization-force-2026-11-29/).
8. WEST KORDOFAN, Sudan — Drone attacks kill 14 civilians.
   Sunday 29 Nov; 8 killed in a vehicle near Fakouki (Wad Banda), 6 at
   a restaurant in Khuwairat market (Al-Adiya). Kordofan Observatory
   blames SAF drones; army denies. REPORTED. Pin (28.25, 11.89).
   Chip "14 KILLED". Art: new — drone + village, or reuse art_kyiv.
   Source: AFP via Arab News, Sudan Times (Radio Dabanga first
   report 14:11 UTC).
9. GOPALGANJ/SHARIATPUR, Bangladesh — 2 killed in clashes ahead of
   Hasina return. Sunday 29 Nov; banned Awami League supporters vs
   governing BNP; Molotov cocktails; 2 dead (one named Ibrahim
   Sepahi), scores hurt. Hasina says she will return 16 Dec.
   REPORTED. Pin (89.83, 23.00). Chip "2 KILLED". Art: reuse
   art_dhaka.
   Source: Al Jazeera (published 29 Nov), AP.
10. KOHLU, Balochistan — 11 coal miners abducted and killed.
    Sunday 29 Nov; gunmen ambushed two trucks of Chamalang miners,
    freed drivers, took miners to mountains and killed them. No claim
    of responsibility. REPORTED. Pin (69.25, 29.90). Chip "11 KILLED".
    Art: new — miners + mountains, or reuse art_kyiv.
    Source: Reuters (https://www.reuters.com/world/asia-pacific/gunmen-kill-11-coal-miners-pakistans-balochistan-2026-11-29/), AP.
11. WASHINGTON — SpaceX denies Iran used Starlink against US forces.
    Denial posted on X Sunday 29 Nov ("patently false… Because it
    never happened"); Pentagon also denied any CENTCOM report. The
    Washington Post report itself was Sat 28 Nov — the 29 Nov news is
    the denial + Pentagon rebuttal. REPORTED. Pin (-77.04, 38.91).
    Chip "NEVER HAPPENED". Art: new — satellite + denial, or reuse
    art_g20.
    Source: Reuters, TechCrunch (https://techcrunch.com/2026/11/29/iran-reportedly-used-starlink-in-military-operations-against-u-s/).
12. TEHRAN — Rial crosses 3 million per dollar, record low.
    Sunday 29 Nov the dollar breached 3,000,000 rials on the free
    market (Bonbast 3.0M; ~3.02–3.05M by midday), first time ever;
    Saturday was ~2.99M. October inflation 88.7% y/y. OFFICIAL (market
    data). Pin (51.39, 35.69). Chip "3M RIALS/$". Art: reuse
    art_markets.
    Source: Reuters/AP, Times of Israel.
13. BEIJING — China says reunification cannot be stopped.
    Taiwan Affairs Office statement Sunday 29 Nov responding to
    Taiwan's 28 Nov local elections (DPP doubled local areas
    controlled). Taipei urged pragmatic dialogue. REPORTED. Pin
    (116.41, 39.90). Chip "NO STOPPING". Art: reuse art_g20.
    Source: Reuters, China Daily Asia.
14. WASHINGTON (US) — Weather alerts cover 63M+ as Thanksgiving
    travel ends. Sunday 29 Nov; CBS/NPR reported 63M+ under alerts;
    wind advisories in 12+ states, gusts 45–60 mph; 1,600+ flights
    delayed, 450+ cancelled Sunday morning; TSA projected ~3M screened
    Sunday (busiest day). REPORTED. Pin (-98.58, 39.83). Chip "63M ON
    ALERT". Art: new — storm clouds, or reuse art_storm.
    Source: CBS, NPR (published 29 Nov 09:18 AKST).
15. VIENNA — OPEC+ keeps output targets unchanged, 2027 quotas
    undecided. Ministerial meeting Sunday 29 Nov (virtual, from
    13:00 GMT); targets held for Q1 2027; capacity-assessment row
    (Iraq disputes 4.9M b/d figure) means no 2027 quotas listed; next
    meeting June 2027. OFFICIAL. Pin (16.37, 48.21). Chip "NO CHANGE".
    Art: reuse art_markets.
    Source: Reuters, Bloomberg.

## ALSO (21)
16. RAMALLAH — First death penalty sought under new Israeli law.
    Military prosecution announced Sunday it will indict Qadri Samara
    (accused of killing Netanel Shukrun near Halamish, 20 Sep) — first
    case under the Death Penalty for Terrorists Law (Knesset passed
    March 2026; mandatory death). Ben-Gvir praised it. O.
    Source: Reuters (https://www.reuters.com/world/middle-east/israel-seek-death-penalty-palestinian-first-case-under-amended-law-2026-11-29/).
17. TOKYO — Japan births rise first time in 11 years. Health
    ministry data released 29 Nov: 320,458 births to Japanese nationals
    Jan–Jun 2026, +1,379 y/y (+0.4%); Tokyo 41,745 (+1,864). O.
    Source: Japan Times (posted 29 Nov).
18. INCHEON — Tugboat and fishing boat collide; captain missing.
    08:30 local Sunday 29 Nov near Daechoji Island; 300-ton tug
    Seongjin 21 vs 9.77-ton fishing boat Minseong 2; 7 aboard tug
    rescued, lone fishing captain missing; PM ordered all-out search. R.
    Source: Korea JoongAng Daily (published 2026-11-29T03:15Z), Yonhap.
19. HONG KONG — Big warehouse fire in Tsing Yi near oil depot.
    Broke out ~17:36 local Sunday 29 Nov; No. 3 alarm; 19 fire engines
    cooling adjacent oil depot; surrounded 19:09; no injuries. R.
    Source: newsdesk.hk, Dimsum Daily (29 Nov 20:25).
20. LONDON — France win inaugural rugby Nations Championship, beat
    South Africa 40–34 at Twickenham, scoring after full time. O. (Sport)
    Source: RFI/France 24.
21. BOLOGNA — Italy win Davis Cup for 4th straight year, beat Spain
    2–1 in the final; Sinner did not play. O. (Sport)
    Source: Sky Sports.
22. LUSAIL — Kimi Antonelli wins Qatar Grand Prix ahead of teammate
    George Russell. O. (Sport)
    Source: CBC/Al Jazeera.
23. SÃO PAULO — Palmeiras win Copa Libertadores, beat Estudiantes
    1–0, 4th title. O. (Sport)
    Source: FIFA.
24. VALENCIA — Marc Márquez ends MotoGP career with 2nd place behind
    Raúl Fernández at the Valencia GP. O. (Sport)
    Source: BBC/Al Jazeera.
25. SYDNEY — England win T20 series 3–1 over Australia, won 4th T20
    by 7 runs; Mitch Marsh 49-ball century in a losing cause. O. (Sport)
    Source: BBC/Sky Sports.
26. SEOUL — Korea's R&D spending rises 6.3% to $104.1bn in 2025,
    5.2% of GDP, 2nd globally behind Israel; 510,192 full-time
    researchers, 5th in the world. O.
    Source: Yonhap via Korea JoongAng Daily (https://www.koreajoongangdaily.com/korea/korea-rd-spending-rises-63-to-1041-billion-in-2025/12995829, published 2026-11-29T05:29Z).
27. BAGHDAD — Iraqi court sentences 7 French ISIS members to life,
    2 more to 15 years; part of proceedings against 47 French
    Islamists transferred from Syria last year. O.
    Source: AFP/Reuters (Nov 29, 15:05 GMT).
28. SYDNEY — Bondi hero Ahmed al-Ahmed awarded Cross of Valour,
    Australia's top civilian bravery award, only 6th recipient; he
    wrestled a gun from a Bondi Beach attacker in Dec 2025. O.
    Source: Reuters (SYDNEY, Nov 29), The Guardian (2026-11-29T01:23Z).
29. SANA'A — Houthis offer ceasefire via Oman: halt strikes on Saudi
    airports/ports in return for reopening Sanaa airport and Yemeni
    ports, oil exports to pay salaries. No immediate Saudi/Oman reply. R.
    Source: AP (11/29/2026 13:58 EST).
30. ALCÂNTARA, Brazil — Innospace's Sebit rocket test succeeds,
    reaching 28.6 km, after August failure; lifted off 3pm local,
    splashed down 90.7 km downrange. O.
    Source: Korea JoongAng Daily (https://www.koreajoongangdaily.com/business/innospace-rocket-rebounds-with-successful-brazil-test/12996571, published 2026-11-29T23:36Z).
31. LEITH HILL, Surrey — BBC tells the story of Darwin's "worm
    stone" at Leith Hill Place, which helped him show how earthworms
    bury objects and reshape soil. R.
    Source: BBC (published 2026-11-29T11:31Z).
32. NINGBO — China's "dolphin skin" propeller coating cuts
    supertanker fuel use 2.6% in a two-year trial; >1M yuan saved per
    ship per year. R.
    Source: SCMP (29 Nov report).
33. SEOUL — Samsung to unveil its first in-house humanoid robot at
    CES 2027 in Las Vegas, after a board demo on 26 Nov; two models
    (HR for factories, HE for research). R.
    Source: Korea JoongAng Daily (https://www.koreajoongangdaily.com/business/samsung-set-to-unveil-first-humanoid-robot-at-ces-2027/12996458, 29 Nov).
34. DUBAI — Fiji win Dubai Sevens men's title, beating Argentina
    21–14 with a late try from Akuila Dranivotua. O. (Sport)
    Source: SVNS/World Rugby (https://www.svns.com/en/news/1049926/fiji-claim-dubai-crown-with-thrilling-final-victory-over-argentina).
35. LONDON — Princess of Wales's cancer documentary "Heal" airs on
    BBC One; she calls cancer a journey and speaks of a "dark time"
    in hospital. O.
    Source: BBC/Radio Times (aired 29 Nov 18:40 GMT; announced 21 Nov).
36. LA CORUÑA — Barcelona thrash Deportivo 5–1, Raphinha hat-trick,
    five points clear at top of La Liga. O. (Sport)
    Source: Reuters (https://www.reuters.com/sports/soccer/raphinha-hat-trick-sends-barcelona-five-points-clear-with-deportivo-rout-2026-11-29/).

Pins for ALSO: RAMALLAH (35.20, 31.90), TOKYO (139.69, 35.68),
INCHEON (126.71, 37.46), HONG KONG (114.17, 22.32),
LONDON (-0.13, 51.51), BOLOGNA (11.34, 44.49), LUSAIL (51.53, 25.48),
SÃO PAULO (-46.63, -23.55), VALENCIA (-0.38, 39.47),
SYDNEY (151.21, -33.86), SEOUL (126.98, 37.57), BAGHDAD (44.36, 33.31),
SANA'A (44.21, 15.35), ALCÂNTARA (-44.41, -2.38),
LEITH HILL (-0.27, 51.18), NINGBO (121.56, 29.87),
DUBAI (55.27, 25.20), LA CORUÑA (-8.40, 43.36).

## REGIONS (sum 36)
EUROPE 10, MIDDLE EAST 10, EAST & SE ASIA 7, OCEANIA 2, N. AMERICA 2,
SUB-SAHARAN AFRICA 1, SOUTH ASIA 2, LATIN AMERICA 2.
(EUROPE: 1,4,5,15,20,21,24,31,35,36. MIDDLE EAST: 2,3,6,7,12,16,22,27,29,34.
EAST & SE ASIA: 13,17,18,19,26,32,33. OCEANIA: 25,28. N. AMERICA: 11,14.
SUB-SAHARAN AFRICA: 8. SOUTH ASIA: 9,10. LATIN AMERICA: 23,30.)
(Format order: EUROPE, MIDDLE EAST, EAST & SE ASIA, OCEANIA, N. AMERICA,
SUB-SAHARAN AFRICA, SOUTH ASIA, LATIN AMERICA.)

## FIELDS (12, sum 36)
War 3, Disaster 3, Politics 5, Diplomacy 3, Security 2, Markets 1,
Rights 3, Business 1, Justice 2, Economy 2, Sport 8, Tech 3.
(War: 3,4,8. Disaster: 14,18,19. Politics: 1,5,6,9,13.
Diplomacy: 2,7,29. Security: 10,11. Markets: 12. Rights: 17,28,35.
Business: 33. Justice: 16,27. Economy: 15,26.
Sport: 20,21,22,23,24,25,34,36. Tech: 30,31,32.)

## STATS (5)
("186", "seats for PP+Vox in Spain (176 needed)"),
("79%", "turnout in Spain, highest since 1982"),
("1,017", "drones Russia says it downed overnight"),
("3M", "rials per dollar — record low for Iran's currency"),
("2M+", "barrels on supertanker hit by a mine in Hormuz").

## TIMELINE (UTC, 8 events)
("01:30", "Bondi hero awarded Cross of Valour"),
("08:30", "Russia: 1,017 drones downed"),
("09:00", "Pakistan troops sent to Saudi Arabia"),
("12:30", "Two tankers hit mines in Hormuz"),
("15:00", "Swiss vote to ease arms exports"),
("16:00", "Antonelli wins Qatar GP"),
("19:00", "Spain polls close"),
("21:00", "PP+Vox win Spain; Sánchez concedes").

## DATE CHECK
Left out (earlier news, NOT 29 Nov):
- Myanmar airstrikes toll >70 (strikes 26–28 Nov; AP toll reported
  29 Nov but first reported 28 Nov)
- Uganda mRNA Ebola vaccine trial (launched 27 Nov)
- United Fidelity Bank seized (Fri 27 Nov; reported 28 Nov)
- Russian flotilla turns back after Benghazi corvette sinking
  (Reuters 27 Nov)
- OpenAI countersues Apple (filed Fri 27 Nov; FT Sat 28 Nov)
- Belgium orders Google to halt AI data-centre construction (Sat 28 Nov)
- Dangote refinery IPO $47bn (28 Nov)
- Mashaba elected Johannesburg mayor (Fri 27 Nov, 170–97 over Zille)
- Honduras bus crash, 9 killed (Sat 28 Nov)
- Laos graduates from UN least-developed list (24 Nov)
- Indonesia boy rescued from 30m borehole (rescue 27 Nov; Al Jazeera
  28 Nov)
- Mike Love, Beach Boys co-founder, dies at 85 (Sat 28 Nov)
- Tbilisi pro-EU rally, tens of thousands (Sat 28 Nov)
- PJ Gallagher dies at 51 (Fri 27 Nov)
- Queen Camilla open letter on reading (Sat 28 Nov)
- Dakar Biennale opens (19–20 Nov)
- Hip hop UNESCO bid charter (signed Mon 23 Nov)
- Amazon "Make Amazon Pay" strike, 20 countries (began Fri 27 Nov)
- Marsa Virgo hijack off Yemen (Sat 28 Nov, 06:30 GMT)
- Longleat hippo calf (announced 26 Nov; BBC 28 Nov)
- Webb galaxy LAP1-B (Kanazawa University announced 26 Nov)
- Siberian cannabis tomb study (Phys.org 28 Nov)
- Yale calorie-restriction/C3a study (ScienceDaily release 28 Nov)
- Vienna men rally vs violence toward women (held Sat 28 Nov;
  Al Jazeera published 29 Nov — event was 28 Nov, excluded)
- Saudi Vision 2030 spending shift (CNBC interview Fri 27 Nov;
  published Sat 28 Nov)
- Sheinbaum/DEA tiplines dispute (complaint filed Fri 27 Nov)
- Sudan army retakes Samsour, Blue Nile (28 Nov)
- Take That 10th No.1 album (announced Fri 27 Nov)
- ATEEZ Billboard 200 No.1 (announced 22 Nov)
- US power-line buildout at 10% of need (OilPrice 28 Nov; paper
  12 Nov)
- Air Force Cloud One breach (Reuters Fri 27 Nov)
- Iran warns Iraq over border crossings (Al Jazeera 28 Nov)
- Nissan China-built PHEVs to Japan (reported 26–27 Nov)
- Leatherback turtles nesting in Ecuador (ScienceDaily 27 Nov;
  study 9 Nov)
- Mount Sinai AHR nerve protein (ScienceDaily 28 Nov; Nature paper
  Apr 2026)
- Iranian director Roustaee denies arrest (denial Sat 28 Nov)
NOT YET:
- Eisenkot minority government deadline (6 Dec, possible extension
  to 20 Dec)
- Hasina returns to Bangladesh (16 Dec)
- Gaza ISF pilot timetable/size (unspecified)
- OPEC+ next meeting (June 2027)
- Samsung humanoid unveiling (CES, 6–9 Jan 2027)

Date-verification notes (borderline calls, for the builder's record):
- Princess of Wales "Heal" (#35): announced 21 Nov, but the film
  itself aired on BBC One on 29 Nov — included on its airing date,
  like a sport result.
- Vienna rally: held Sat 28 Nov and reported 29 Nov — excluded,
  the event predates 29 Nov.
- Webb galaxy, cannabis tomb, Yale study: evidence points to 26–28
  Nov first reports — dropped unless re-verified.
- Houthi ceasefire (#29): al-Mashat's televised speech was Sunday
  29 Nov; AP timestamp 13:58 EST 29 Nov.

## Masthead / strips
Masthead: "Sunday 29 November 2026"
Subhead: "Spain swings right · Pakistan sends troops to Saudi Arabia ·
Two tankers hit mines in Hormuz"
Top strip: "THE WORLD IN ONE DAY · 36 STORIES · 8 REGIONS · 12 FIELDS ·
ALL FIRST REPORTED ON SUNDAY 29 NOVEMBER 2026"
ALSO header: "ALSO ON SUNDAY 29 NOVEMBER"
Footer sources: "Reuters, AP, AFP, BBC, Al Jazeera, The Guardian,
Korea JoongAng Daily, SVNS"

## Art plan
Reuse from round-1 draw_page.py: art_riyadh (Kyiv drones, Pakistan
troops), art_vote (Madrid, Bern), art_markets (Tehran rial, OPEC+),
art_hormuz (Hormuz tankers), art_g20 (Beijing, SpaceX), art_collapse
(Gaza ISF), art_kyiv (Sudan, Balochistan), art_dhaka (Bangladesh),
art_football (sport ALSOs), art_capsize (Incheon).
New art needed (keep each strictly inside its box, no overflow, and
NO art repeated across stories — each story gets a visibly distinct
illustration, per Gavin's 29 Nov note on news28 round 1):
- madrid: ballot box + parliament
- pakistan: soldiers + Saudi flag
- eisenkot: parliament + broken table
- sudan: drone + village
- balochistan: miners + mountains
- spacex: satellite + denial stamp
- weather: storm clouds + lightning
- ramallah: courthouse + gavel
- tokyo: baby + rising chart
- hongkong: warehouse fire + depot
- france rugby: trophy + rugby ball
- davis cup: trophy + tennis ball
- qatar gp: F1 car + chequered flag
- palmeiras: football trophy + green
- marquez: motorbike + farewell flag
- t20: cricket bat + ball
- korea rd: lab flask + chart
- baghdad: courthouse + scales
- bondi: medal + beach
- sanaa: dove + ceasefire handshake
- alcantara: rocket + launch pad
- leith hill: stone + earthworms
- ningbo: propeller + dolphin
- samsung: humanoid robot
- fiji: rugby sevens + trophy
- heal: documentary camera + mountains
- barcelona: football + hat-trick ball
Update LEAD_ART/MEDIUM_ART dicts and build() strings (masthead, subhead,
top strip, ALSO header, DATE CHECK text, footer sources).
