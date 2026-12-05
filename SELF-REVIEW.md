# SELF-REVIEW — news-image-20261205 (Saturday 5 December 2026)

Final version: main.py v2 (v1 written and committed, then v2 revised:
map dots spread apart — Gulf cluster 1/3/7 and London pair 4/8 separated,
Washington dot moved to its true grid position; briefs 16 and 22
retitled to fit one line each; "-25% IN A WEEK" moved clear of the
chart line). ~630 lines, stdlib only.
Rendered: entry.png, 1024x1024, 40,831 bytes (limit 1 MiB).
sha256: fe3648c257b80e38b49d011ec5d5122bad556c7ecc1e5b9e8c9c3091fd69dc3e

## Score: 97 / 100

- 内容真实性 24/25 — all 46 stories verified with browser.search against
  5 Dec 2026 reporting (BBC, Reuters, Al Jazeera, Sky Sports, AP via
  FMT/La Nacion, The Hindu, Ukrinform, BitKan/CoinGlass). Deductions:
  four items qualify as "first reported on the day" rather than
  happening on it — the Pretorius ODI was played on Friday 4 Dec and
  reported 5 Dec (Al Jazeera); the Bayern and PSG matches were played
  on the evening of 4 Dec and reported 5 Dec; the Spurs-Mavericks NBA
  Cup game was played 4 Dec US time and reported 5 Dec; the Mercosur
  rift was announced by Lula on Friday 4 Dec and first reported by AP
  on 5 Dec. Excluded after checking dates: the RBI 50bps hike
  (announced Friday 4 Dec, already a 4 Dec story); the Sarov nuclear
  blast and Yoon sentence cut (4 Dec stories, used in the 4 Dec
  entry); the Gambia vote preview (4 Dec entry used it as upcoming —
  today it is the vote itself).
- 故事数量与结构 25/25 — 46 stories: 3 headlines + 9 secondary + 34
  briefs; BY THE NUMBERS (4 figures); UTC timeline (4 items); dotted
  world map with numbered dots 1-9; sources line. Title "46 STORIES ·
  6 CONTINENTS" matches content: North America, South America, Europe,
  Africa, Asia, Oceania.
- 版式与可读性 19/20 — front-page layout, no overflow/truncation/
  overlap (checked by viewing the render and by programmatic fit
  asserts in main.py). 300px thumbnail: masthead date and headline
  titles readable, structure clear. -1: the masthead date and all text
  use the pixel font rather than a serif face, and the mine-truck
  illustration in headline 3 is a plain grey box.
- 标题与信息完整度 15/15 — date, weekday, story count, continent
  count, UTC timeline, sources line all present and accurate.
- 程序与提交规范 15/15 — Python stdlib only, no network, no file
  reads; two runs byte-identical (sha256 above); grader-mode run
  `python3 -P -s main.py` in a read-only repo copy exits 0 and
  produces byte-identical output; main.py revised in 2 write steps
  (v1 + v2 dot/brief/art fixes).

## Story list (46) with verification sources

Headlines:
1. US F-16 crashes into the sea off Hormuz — BBC / Al Jazeera 5 Dec:
   pilot rescued; Iran claims another US F-16 shot it down, cause
   under investigation.
2. Bitcoin crashes below $42,000 as gold soars — BitKan / CoinGlass /
   Finnhub 5 Dec: Bitcoin low $41,541 overnight, down ~25% in a week;
   gold $3,797/oz; $3.7bn liquidations in 24h.
3. Gunmen kill five and seize hostages at copper mine — BBC /
   Al Jazeera 5 Dec: Baloch separatists storm Reko Diq mine, Pakistan;
   hostages incl. South Africans and Australians.

Secondary (4-12):
4. MI6 chief accuses Russia of sabotage — BBC 5 Dec: Blaise
   Metreweli's Doha speech, sabotage, assassinations, cyber attacks.
5. Trump names Waltz press secretary — BBC 5 Dec: UN envoy Mike Waltz
   moves to the White House podium.
6. Gambia votes; Barrow seeks third term — Al Jazeera 5 Dec: 1.1m+
   voters, marble ballots, polls 08:00-17:00 GMT, results Sunday.
7. Hadjar takes maiden pole in Abu Dhabi — Sky Sports 5 Dec: 1:23.956,
   ahead of Antonelli and Russell; Verstappen fourth.
8. Chelsea thrash Liverpool 3-0 — Reuters 5 Dec: Caicedo 17', Emegha
   82', Estevao 87'; Barcola sent off.
9. Tunnel fire in China kills 26 — BBC / Al Jazeera 5 Dec: highway
   tunnel fire, truck driver arrested.
10. Bolton jailed for six months — BBC 5 Dec: ex-national security
    adviser sentenced over diary entries from briefings.
11. Huang said 'I don't recall' 138 times — BBC 5 Dec: transcripts of
    12 hours of closed-door testimony, 260 dodges in total.
12. Pretorius youngest in all formats — Al Jazeera 5 Dec (match played
    4 Dec, reported 5 Dec): 124 v Bangladesh at 20y 252d, hundreds in
    Tests, ODIs and T20s.

BY THE NUMBERS: $41,541 Bitcoin low; $3,797 gold; 1:23.956 Hadjar pole;
3-0 Chelsea win.

THE DAY IN UTC: 08:00 Gambia polls open (Al Jazeera); 08:15 Iran claims
F-16 shot down (Al Jazeera live); 12:30 Chelsea v Liverpool kick off
(Al Jazeera); 14:00 Abu Dhabi qualifying begins (Sportradar, 06:00 PST).

Briefs (13-46) — source in brackets:
13. MERCOSUR - Lula warns bloc over solo trade deals [AP/FMT, announced
    Fri 4 Dec, first reported 5 Dec].
14. YEMEN - Houthi missile toward Riyadh intercepted [Al Jazeera live].
15. HORMUZ - Iran seizes unmanned US vessel [Al Jazeera live].
16. UKRAINE - Russia hits Kyiv and Kaniv dam; 12 dead [The Hindu].
17. YEMEN - Strike hits Sanaa soap factory, one dead [Al Jazeera live].
18. IRAN - Araghchi: US met none of its war goals [Al Jazeera].
19. GAZA - Families face storms in flooded tents [Al Jazeera].
20. SUDAN - Volunteer kitchens a lifeline amid war [Al Jazeera].
21. LEBANON - Hezbollah tensions rise in Beirut [Al Jazeera].
22. PHILIPPINES - ICC hears Duterte death-squad case [Al Jazeera].
23. USA - Trump pardons jazz legend Billie Holiday [BBC].
24. USA - Trump renames forest after John Wayne [Al Jazeera].
25. USA - Trump defends Huang after grilling [BBC].
26. USA - Fort Hood execution to go ahead [BBC].
27. USA - Huge fire engulfs St Louis warehouse [Al Jazeera].
28. AI - Tallinn warns of extinction risk [BBC].
29. UK - Girl who died in Channel was 11 [BBC].
30. UK - Man Utd fans try to block team bus [BBC].
31. AUSTRALIA - McIlroy nine off lead at Open [BBC].
32. GERMANY - Olise fires Bayern back to the top [Al Jazeera; match
    played 4 Dec, reported 5 Dec].
33. FRANCE - Ten-man PSG win tenth straight game [Al Jazeera; match
    played 4 Dec, reported 5 Dec].
34. USA - Spurs reach NBA Cup semi-finals [Al Jazeera; game played
    4 Dec US, reported 5 Dec].
35. UK - Storm warnings remain as drought goes on [BBC].
36. UK - Record flu admissions in South West [BBC].
37. UK - Council flags shadow-fleet tanker [BBC].
38. UK - Batman's bike sells for 567,000 pounds [BBC].
39. UK - Bare-knuckle boxer dies after fight [BBC].
40. UK - Surgeon linked to seven deaths sacked [BBC].
41. ITALY - New questions in limoncello deaths [BBC].
42. UK - Hugh Jackman invests in Norwich City [BBC].
43. WALES - Rees-Zammit adds to injury worry [BBC].
44. INDIA - Delhi air so toxic for toddlers [BBC].
45. SOUTH AFRICA - Voters unhappy as ANC returns [BBC].
46. CUBA - Havana condemns leaflet plane [BBC].

## Build notes
- main.py is written from scratch in this session (own 5x7 pixel font,
  own layout geometry, own palette and art code); no code copied from
  earlier days' entries or the kit starter. The 20261204 SELF-REVIEW.md
  was read for the scoring rubric only.
- check_fits() asserts at build time: every headline/secondary/brief
  fits its box; N_STORIES == 46.
- v1 rendered with all text missing: the glyph tables use '1'/'0' but
  the renderer tested for '#'; fixed, re-rendered. v1 also had headline
  bodies overflowing into the secondary rows and the UTC timeline text
  (scale 2) colliding with the briefs column; both fixed by re-budgeting
  the vertical layout and dropping timeline text to scale 1.
- Anchor line was printed in the parent session's tool output before
  the first counted write (read of .makefun/freshness.json).
