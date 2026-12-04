# Research ledger: world news of Friday 4 December 2026

Third edition: 28 stories on a 4 x 7 card grid, each with a verification badge, a "why it matters" line and
its sources. Six figures from those stories run across the top.

## Method

- Fetched with curl, 4 December 2026 from about 23:40 UTC: 54 section RSS feeds, then 73 article pages.
  Every fact on the page was read in the article text, not taken from a feed summary.
- Outlets read (12): The Guardian, BBC News, DW, Al Jazeera, France 24, NPR, ABC Australia, RNZ, CNA,
  The Hindu, Africanews, Middle East Eye (MEE).
- France 24 article pages return 403 to curl, so France 24 is used for cross-reading feeds only and is not
  the named source of any card. AP and Reuters refuse direct fetches; their copy appears only as carried
  by the outlets above, and is marked "(Reuters)", "(AFP)" where the page I read was wire copy.
- Times are UTC, from the article's `datePublished`; where a page has none (RNZ, MEE live blog), the feed
  `pubDate`.
- Date test: the event happened on 4 December 2026 in its own time zone, or was first reported that day.

## Badge rules as applied

- **CONFIRMED** - the fact is carried by two outlets whose reporting does not rest on the same single
  source (different agencies, or an agency plus the outlet's own reporter).
- **OFFICIAL** - the fact is a statement or act of a government body, court, central bank or state
  agency. Used even when two outlets carry it, if both are relaying that one official source.
- **CLAIM** - one party asserts it and no outlet has verified it.
- **UNVERIFIED** - only one outlet in my fetch reports it (including one outlet relaying another's exclusive).

Two calls worth stating: the lead is OFFICIAL, not CONFIRMED, because the Guardian and The Hindu both ran
the same AFP report of one police news conference, and AFP said it could not reach Wamena. Hungary is
CLAIM, not OFFICIAL, because it is a prime minister describing his predecessor's conduct from an internal
review that has not been published.

## Ledger

| # | Region | Headline on the page | Source URL | Published (UTC) | Badge | What supports the badge |
|---|---|---|---|---|---|---|
| 1 | Asia | Indonesian police count 64 dead after two days of Papua riots | https://www.theguardian.com/world/2026/dec/04/riots-papua-independence-movement-indonesia ; https://www.thehindu.com/news/international/indonesian-riots-linked-to-papua-independence-kill-64-displace-thousands/article71776827.ece | 07:38 (updated 14:46) ; 11:20 | OFFICIAL | National police spokesman Johnny Isir, news conference in Jayapura. Both outlets carry AFP. CNA, DW, RNZ still gave the earlier count of 62 |
| 2 | Asia | India's central bank raises its repo rate by half a point to 6% | https://www.thehindu.com/business/Economy/rbi-mpc-monetary-policy-updates-december-4-2026/article71775878.ece | 05:16 | OFFICIAL | Reserve Bank of India policy statement, Governor Sanjay Malhotra |
| 3 | Asia | Japan court recognises French same-sex marriage in a first | https://www.channelnewsasia.com/east-asia/japan-courts-recognises-overseas-same-sex-marriage-first-ruling-6604161 ; https://www.dw.com/en/japanese-court-backs-overseas-same-sex-marriage-for-first-time/a-80138279 | 05:48 ; 10:55 | OFFICIAL | Court ruling near Osaka. "First" is the couple's lawyer's reading ("appears to be the first"); the city may appeal |
| 4 | Asia | Hong Kong jury convicts three of murdering influencer Abby Choi | https://www.bbc.co.uk/news/articles/ckm2my74gn6ro ; https://www.theguardian.com/world/2026/dec/04/hong-kong-court-finds-ex-husband-and-in-laws-guilty-of-influencer-abby-chois | 04:16 ; 05:24 | OFFICIAL | Jury verdict in a Hong Kong court on Friday |
| 5 | Asia | Starlink says it has cleared India's security rules for launch | https://www.bbc.co.uk/news/articles/cklyewwqz4peo ; https://www.thehindu.com/business/starlink-claims-security-norms-met-but-india-launch-awaits-spectrum-and-approvals/article71776941.ece | 06:38 ; 12:49 | CLAIM | The company's own statement on its India webpage; no Indian authority confirms it in either report |
| 6 | Europe | Blast kills five at Russia's Sarov nuclear weapons research centre | https://www.bbc.co.uk/news/articles/c8zx9325q13eo ; https://www.dw.com/en/explosion-at-russian-nuclear-research-center-kills-5-employees/a-80138476 | 08:49 ; 08:55 | CONFIRMED | BBC's own reporting and DW (Reuters, AFP). Blast was Thursday evening, first reported Friday |
| 7 | Europe | UK and France brand Russia's 'leaked call' transcript fake | https://www.bbc.co.uk/news/articles/ck987p066nllo ; https://www.theguardian.com/world/2026/dec/04/burnham-and-macron-rebuke-russia-for-crude-disinformation-over-supposed-kaliningrad-plot | 17:30 ; 18:49 | CONFIRMED | Joint UK-France statement and the summoning of both ambassadors, reported separately by BBC and Guardian. The badge covers that the two governments said it; whether the transcript is fake is their assertion |
| 8 | Europe | WEF picks outgoing ECB chief Lagarde as its next chair | https://www.dw.com/en/christine-lagarde-elected-to-head-wef-in-davos-as-ecb-stint-wraps-up/a-80146521 ; https://www.aljazeera.com/economy/2026/12/4/outgoing-ecb-president-lagarde-picked-to-head-world-economic-forum | 20:03 ; 20:19 | CONFIRMED | DW (AFP, AP, Reuters) and Al Jazeera (AFP, Reuters) |
| 9 | Europe | Remains of 21 more infants found at Ireland's Tuam home | https://www.bbc.co.uk/news/articles/c6jrezve7yw5o | 13:37 | OFFICIAL | Update from the state office running the excavation (ODAIT), covering nine weeks to 30 November, published Friday |
| 10 | Europe | Hungary's PM Magyar says spies targeted critics under Orbán | https://www.theguardian.com/world/2026/dec/04/peter-magyar-viktor-orban-hungary-intelligence-agency | 15:44 | CLAIM | Magyar's Friday briefing on an unpublished internal review; one outlet |
| 11 | Middle East | Iran's Guards say three tankers hit mines in Hormuz strait | https://www.thehindu.com/news/international/irans-revolutionary-guards-say-three-oil-tankers-hit-naval-mines-in-strait-of-hormuz/article71778585.ece ; https://www.middleeasteye.net/live-blog/live-blog-update/us-hits-second-iranian-sea-drone-week-attempting-mine-hormuz | 17:09 ; 18:21 | CLAIM | IRGC navy via Iranian state TV; "Reuters could not independently verify the report". US Central Command said the same day the lanes "remain clear of sea mines" |
| 12 | Middle East | Hezbollah supporters protest for a fourth day, clashing in Beirut | https://www.dw.com/en/protests-clashes-in-lebanon-as-hezbollah-calls-day-of-rage/a-80144708 ; https://www.thehindu.com/news/international/hezbollah-will-cut-off-the-hand-of-anyone-who-targets-group-official/article71778507.ece | 17:30 ; 17:00 | CONFIRMED | DW (AFP, Reuters) and The Hindu (AFP); MEE live blog 21:26 also reports the fourth day |
| 13 | Middle East | Eisenkot races to seal Israeli coalition ousting Netanyahu | https://www.theguardian.com/world/2026/dec/04/israel-eisenkot-races-to-form-government-before-sunday-deadline ; https://www.channelnewsasia.com/world/eisenkot-promises-new-israel-government-next-week-rejecting-netanyahu-6605641 | 15:04 ; 17:01 | CONFIRMED | Guardian's own reporter and CNA (agency copy) |
| 14 | Middle East | Israeli army says it killed six armed suspects in south Syria | https://www.middleeasteye.net/live-blog/live-blog-update/operation-southern-syria-ends-after-six-suspects-eliminated-israeli ; https://www.thehindu.com/news/international/syria-says-will-not-tolerate-any-violation-of-israel-truce-state-media/article71778595.ece | 18:57 ; 17:13 | CLAIM | The Israeli military's own account; Syria's response (state media) does not confirm the toll |
| 15 | Middle East | Pakistan's Sharif urges Iran-US talks at Tehran ECO summit | https://www.aljazeera.com/news/2026/12/4/iran-seeks-collective-cooperation-as-it-hosts-eco-summit-months-into-war ; https://www.middleeasteye.net/live-blog/live-blog-update/pakistans-sharif-and-irans-pezeshkian-hold-talks-tehran | 20:05 ; 17:10 | CONFIRMED | Al Jazeera (own correspondent, AP, Reuters) and MEE (Sharif's office) |
| 16 | Africa | At least 23 migrants die as boat sinks off Tunisia's east coast | https://www.thehindu.com/news/international/several-african-migrants-die-after-boat-sinks-off-tunisia-updates/article71778822.ece ; https://www.dw.com/en/tunisia-at-least-23-people-dead-after-migrant-boat-capsizes/a-80147052 ; https://www.aljazeera.com/news/2026/12/4/four-children-among-23-migrants-found-dead-after-boat-sinks-off-tunisia | 21:05 ; 23:02 ; 23:02 | CONFIRMED | Two separate sources: a migrant rights group head (Reuters) and a government spokesperson (AFP) |
| 17 | Africa | Madagascar seeks arrest of ex-leader Rajoelina over Iran jets | http://www.africanews.com/2026/12/04/rajoelina-faces-international-warrant-over-planes-sent-to-iran/ | 18:07 | OFFICIAL | Justice ministry: Anti-Corruption Court issued international warrants. The article gives no day for the court order; it is in as first reported on 4 December |
| 18 | Africa | TikTok pulls migrant-boat videos after Senegal police complaint | http://www.africanews.com/2026/12/04/tiktok-removes-migrant-boat-videos-after-senegal-police-complaint-reuters-exclusive/ | 13:07 | UNVERIFIED | One outlet, relaying a Reuters exclusive of Friday (TikTok confirmed to Reuters) |
| 19 | Africa | Report: UAE sent hundreds of military trucks to Sudan's RSF | https://www.middleeasteye.net/news/uae-used-somalilands-berbera-port-supply-rsf-hundreds-military-vehicles-report | 17:59 | UNVERIFIED | One outlet, relaying a Bloomberg report of Friday about deliveries in late 2025 |
| 20 | Americas | US economy sheds 6,000 jobs in November against forecast gain | https://www.bbc.co.uk/news/articles/c5y4jgzp8n3mo ; https://www.theguardian.com/business/2026/dec/04/us-jobs-unemployment-november | 14:14 ; 13:41 | OFFICIAL | US Bureau of Labor Statistics release of Friday |
| 21 | Americas | Nvidia shares fall 8% as it delays filing amid probe of its CEO | https://www.theguardian.com/technology/2026/dec/04/nvidia-delays-filing-quarterly-report ; https://www.bbc.co.uk/news/articles/cqgm340l8x41o | 22:58 ; 17:01 | CONFIRMED | Guardian (Reuters): delay and "8% decline during market hours"; BBC: closed "nearly 8% down", Nasdaq down 2.4% |
| 22 | Americas | John Bolton sentenced to six months over classified material | https://www.bbc.co.uk/news/articles/cwvg2ryy4np3o ; https://www.npr.org/2026/12/04/nx-s1-6065515/john-bolton-sentenced-prison-classified-material | 18:35 ; 19:33 | OFFICIAL | Sentence passed by Judge Theodore Chuang |
| 23 | Americas | TSMC adds $100bn to its Arizona chip plans as Trump attends | https://www.channelnewsasia.com/business/tsmc-invest-additional-100-billion-in-us-6605976 ; https://www.aljazeera.com/economy/2026/12/4/trump-joins-tsmc-groundbreaking-for-arizona-chip-campus | 20:07 ; 21:02 | CONFIRMED | CNA (agency copy) and Al Jazeera's own reporter |
| 24 | Americas | Leaflets urging free elections dropped from plane over Havana | https://www.npr.org/2026/12/04/nx-s1-6065247/planes-drop-leaflets-cuba ; https://www.bbc.co.uk/news/articles/cm894q94xy08o | 17:45 ; 20:54 | CONFIRMED | NPR (AP journalists saw a plane) and BBC's own correspondent. NPR's witnesses say two planes, BBC one; the page says "plane" |
| 25 | Oceania | Woolworths faked discounts in Australia, federal court rules | https://www.bbc.co.uk/news/articles/ckgj3wdp62glo ; https://www.theguardian.com/australia-news/2026/dec/04/coles-and-woolworths-illegally-misled-customers-on-prices-you-can-bet-your-tiny-teddy-theyre-still-playing-tricks | 00:22 ; 05:42 | OFFICIAL | Federal Court of Australia, Justice Michael O'Bryan, Friday |
| 26 | Oceania | Australian heatwave breaks December records, hits 44.9C | https://www.theguardian.com/australia-news/2026/dec/04/australia-heatwave-temperatures-nsw-queensland-nt-wa-act-fire-danger ; https://www.abc.net.au/news/2026-12-05/heatwave-weather-intensifies-across-australia/107463152 | 07:00 ; 19:20 | CONFIRMED | December records on Friday are in both (Guardian: Jervis Bay, Green Cape; ABC: Bellambi). The 44.9C at Morawa is in the Guardian only |
| 27 | Oceania | Cyclone Xavier re-forms north of Fiji, a rare event: Met Service | https://www.rnz.co.nz/news/pacific/2998156/ex-cyclone-reforms-in-the-pacific-a-rare-event-says-fiji-met-service | 04:28 | OFFICIAL | Fiji Meteorological Service lead forecaster |
| 28 | Oceania | Thousands of lights mark a year since the Bondi Beach attack | https://www.channelnewsasia.com/world/bondi-beach-attack-anniversary-thousands-lights-6604761 ; http://www.africanews.com/2026/12/04/australia-sydney-marks-hanukkah-with-moving-tribute-to-bondi-attack-victims/ | 10:52 ; 15:51 | CONFIRMED | CNA (Reuters) and Africanews (AFP). The installation opened Friday, the first day of Hanukkah; the attack's date was 14 December 2025 |

## Counts

- By region: Asia 5, Europe 5, Middle East 5, Africa 4, Americas 5, Oceania 4 = 28.
- By badge: OFFICIAL 10, CONFIRMED 12, CLAIM 4, UNVERIFIED 2 = 28.

## Why Papua leads

It carries the largest human cost of the day and its figures were new on Friday: the toll rose from 62 to
64 and the displacement count (more than 11,100) was first given at the Friday police news conference.

## The six numbers

| Figure | Label on the page | Card | Source text |
|---|---|---|---|
| 64 | dead in Papua riots, Indonesian police say | 1 | Guardian/AFP, The Hindu/AFP: "the death toll stood at 64" |
| 6% | India's repo rate after a half-point rise | 2 | The Hindu: "increased the repo rate by 50 basis points (bps) to 6 per cent" |
| −6,000 | US jobs in November; +90,000 was forecast | 20 | BBC: "shed 6,000 jobs in November"; "had expected the economy to add 90,000" |
| $100bn | added by TSMC to its Arizona chip plans | 23 | Al Jazeera: "announced an additional $100bn"; CNA headline "additional $100 billion" |
| 23 | migrants dead in sinking off Tunisia | 16 | The Hindu/Reuters, DW, Al Jazeera: "At least 23" |
| 44.9°C | at Morawa in Australia's heatwave | 26 | Guardian: "Morawa ... which reached 44.9C" (as of 5pm AEST Friday) |

Other figures in card text: 11,100 displaced (Guardian/AFP); 21 and 130 at Tuam (BBC); 8% and 2.4% (Guardian/Reuters,
BBC); $265bn previously planned by TSMC (Al Jazeera); ten nations at the ECO summit (Al Jazeera); five jets
(Africanews); category 2 (RNZ).

## Dated 4 December but left off the page

- Kept out for space: Sweden's Kristersson begins second term (DW 14:43); Colombia arrests three over media
  bombings (Al Jazeera 21:12); US Supreme Court declines to halt Nidal Hasan's execution (BBC 19:26, NPR);
  Saudi-led coalition downs a Houthi missile (MEE 23:04); Paris meeting on Russia's shadow fleet (Al Jazeera
  18:00); Botswana Star diamond on show (BBC 14:55); Union Buildings UNESCO plaque (Africanews); Whanganui
  water limits (RNZ 03:13); Kim Jong Un returns from China (CNA 02:33); Duterte testifies (CNA 04:02);
  AirAsia carbon surcharge (CNA, The Hindu); FTSE 100 passes 11,000 (Guardian 11:19); Meta bans 1.8m
  accounts (DW 23:22); Malm deported from France (Guardian 17:33).
- The earlier edition's "forty nations" for the Paris meeting is not used: the Al Jazeera text I re-read
  lists signatories and gives no count.

## Failed the date test

- Edmundo González returns to Venezuela; Carney drops Canada's 2030 target; Democrats reach 260 House seats;
  Mexico mayors arrested; France returns remains of six Indigenous Guianans; UNESCO lists Algeria's zellige;
  Jensen Huang's Senate hearing; WMO El Niño warning - all Thursday 3 December or earlier.
- The Gambia's election and Nidal Hasan's execution - Saturday 5 December.
- Barrick Reko Diq hostage-taking - announced Saturday 5 December local time.

## Layout check (measured)

`check_layout.py` redraws every text run alone with the renderer's fonts and coordinates, reads its ink box
in pixels, and compares it with the cell, the badge rectangle and the neighbouring runs; then it reads
`entry.png` and requires the gutters and the strip between body text and source line to be paper only.
`build.py` runs it after every render and fails on any miss.

Iterations:
1. First render: 13 headlines needed a third line and were cut; 2 cards ran body text into the source line.
   Headlines reworded.
2. Second render: no cut text, but two-line "why" text sat on the source line in all 28 cards (pixel check
   found ink in the strip above the source in every card). Every "why" cut to a single line.
3. Third render: clean. Smallest clearances: headline to cell edge 2 px, why to cell edge 12 px, body text
   to source line 11 px, body text to badge 6 px, source to badge 53 px, source to row rule 3 px. Lead is card 1.
