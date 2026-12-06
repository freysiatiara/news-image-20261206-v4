# STATUS — news-image-20261206 v4

- Design: 20 stories, 3-tier hierarchy (masthead + 4-metric strip / 4 hero
  scenes / annotated world map + 16 dispatch cards), per Freysia's v4 order.
  Zero date contamination: every card carries a verified `6 DEC` tag or a
  pure 6 Dec 2026 fact. No "Date Check" box, no mention of 4, 5, or 7 Dec.
- Render: Python 3 stdlib only (`main.py`, fresh in-session, ~470 lines).
  Pure-vector scenes + 5x7 bitmap font, hand-drawn world map (pixel
  silhouettes — a true equirectangular map would squash 3x at 116px tall).
- Output: `entry.png` 1024x1024, 29,343 B (limit 1 MiB). Runtime ~0.7 s.
- Determinism: two sequential runs from a foreign cwd, identical sha256
  `61f8f7915a497d852a479bfb1d2e936425d933a2d7340c518a1286d858ddefd9`.
- Self-audit: full-res + 300x300 downscale inspected. Zero text overlap,
  zero clipped headlines. Masthead, strip numbers, hero captions and map
  pins stay readable at 300px. Known trade-off: dispatch-card body text is
  14px glyphs (scale 2) — the 4-column grid physically cannot fit 16-18px
  headlines; hierarchy (masthead/strip/heroes) carries small-size legibility.

## Final story list (20) + date verification

Heroes:
1. GAZA — Israel kills Hamas military chief Nafiz Sobaih in overnight Gaza
   City strike (IDF+Shin Bet, Netanyahu ordered; 4-6 dead incl. 2 children;
   5th chief since Oct 2023; Hamas confirmed). Reuters, 6 Dec.
2. TEXAS — US military executes Nidal Hasan (Fort Hood 2009 shooter) by
   firing squad; first US military execution since 1961. 6 Dec.
3. GAMBIA — Vote count 6 Dec: Barrow leads ~49.9% with 64.15% counted by
   10:00 GMT (164,694 votes vs Darboe 27.94%). Election was 5 Dec; the
   COUNT is the 6 Dec news — framed as count, not election day.
4. HORMUZ — Five tankers ablaze, per Iran (IRGC claim). 6 Dec.

Dispatch cards:
5. EUROPE — Russia strikes Ukraine, 5 killed 40 hurt, Kaniv dam hit. 6 Dec.
6. MIDDLE EAST — Eisenkot races Sunday deadline to form government. 6 Dec.
7. ASIA — Fujian tunnel fire, China, 26 dead. 6 Dec.
8. OCEANIA — Shark kills surfer Phillip Davies, 22, Handkerchief Beach NSW.
   6 Dec.
9. OCEANIA — Australia under-16 social-media ban hits 1.5M accounts. 6 Dec.
10. LATAM — Ecuador floods kill 1, 3 missing (El Nino). 6 Dec.
11. EUROPE — 3 migrants dead in the Channel in 2 days. 6 Dec.
12. AFRICA — Senegal president visits Bargny families. 6 Dec.
13. EUROPE — France halves tourist visas for Russians. 6 Dec.
14. MIDDLE EAST — Houthis threaten Al-Faisaliah tower + Aramco HQ, Riyadh.
    6 Dec.
15. MIDDLE EAST — Hezbollah protests, Lebanon, 80 hurt. 6 Dec.
16. MIDDLE EAST — Gaza rains flood 12 tent camps, 4,000+ displaced. 6 Dec.
17. TECH — OpenAI + Anthropic warn of internet encryption flaws. 6 Dec.
18. ASIA — Barrick halts Reko Diq mine, Pakistan, 8 hostages dead
    (suspension first reported 6 Dec by NPR/AP — framed as the suspension,
    the 6 Dec news; the attack itself was 5 Dec and is NOT the story).
19. EUROPE — Le Pen meets Meloni in Rome. 6 Dec.
20. MARKETS — Bitcoin slides below $42,000, first time in 3 years. 6 Dec.

Excluded after verification (wrong date): Gaia 2-billion-star map (2-3 Dec),
Iceland first Women's World Cup (match Sat 5 Dec), Canada CONCACAF W title
(final Sat 5 Dec), Chelsea-Liverpool 3-0 (headline garbled/unverified),
Lula operation (Sat 5 Dec), Machado convoy attack (Sat 5 Dec), TSMC Arizona
groundbreaking (4 Dec US), Azores floods (5 Dec, no verified 6 Dec
development). Russia-Ukraine "12 dead" from the task brief was NOT used —
the verified 6 Dec figure is 5 killed / 40 hurt.

## Snapshot strip
5 tankers ablaze · 26 killed, Fujian fire · 1.5M accounts in AU ban ·
64% Gambia counted.
