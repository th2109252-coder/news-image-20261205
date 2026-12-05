# 5 December 2026 in 46 sourced stories

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/th2109252-coder/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/th2109252-coder/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty
**news-image-20261205**: "Sum up 5 December's world news in one image."

![5 December 2026 in 46 sourced stories](entry.png)

## What is in the image

`entry.png` (1024×1024) sums up Saturday 5 December 2026 in 46 stories,
grouped into Conflict & World, Politics & Justice, Economy & Markets, and
Climate · Health · Science · Sport, plus a market-close snapshot.

Every story names its source and carries a status tag that follows how that
source reported it:

- **CONFIRMED** — settled fact reported as done
- **DEVELOPING** — still unfolding when reported
- **REPORTED** — attributed or single-source reporting
- **ANNOUNCED** — officially announced, not yet carried out
- **SCHEDULED** — set for a stated near date

## Rebuild it

```bash
python3 main.py   # writes entry.png (needs Pillow and DejaVu fonts)
```

`main.py` holds the full story list with sources and statuses, and renders
the image from that data. Nothing in the image is unsourced: headlines are
short summaries of the named outlets' 5 December 2026 reporting.

## The 46 stories

| # | Headline | Source | Status |
|---|----------|--------|--------|
| 01 | Hostages seized at Pakistan's Reko Diq mine; five killed | Reuters | DEVELOPING |
| 02 | Two tankers ablaze off UAE after Hormuz attacks | UKMTO | DEVELOPING |
| 03 | US F-16 down near Hormuz; pilot rescued, cause disputed | BBC | DEVELOPING |
| 04 | Russian missile attack on Kyiv kills two, wounds 11 | Al Jazeera | REPORTED |
| 05 | Blast at Russia's Sarov nuclear centre kills five | Open Chronicle | REPORTED |
| 06 | Saudi Arabia intercepts Houthi missile aimed at Riyadh | One Turn | REPORTED |
| 07 | Indonesia Papua unrest death toll reaches 62 | One Turn | DEVELOPING |
| 08 | Gaza camps flood as meningitis cases pass 570 | WHO | DEVELOPING |
| 09 | Gaza stabilisation force could deploy in 30-60 days | Associated Press | ANNOUNCED |
| 10 | UAE quits four-nation Sudan mediation group | Artesh | REPORTED |
| 11 | Germany rushes IRIS-T air-defence missiles to Ukraine | Artesh | REPORTED |
| 12 | Russia expands military sites near Finland | Reuters | REPORTED |
| 13 | Gambians vote on Barrow's third-term bid | One Turn | DEVELOPING |
| 14 | Supreme Court clears Fort Hood shooter's execution | Reuters | CONFIRMED |
| 15 | Bolton sentenced to six months over classified files | Euronews | CONFIRMED |
| 16 | Democrats lock in 260 House seats after recount | Associated Press | CONFIRMED |
| 17 | Senate passes Epstein files bill unanimously | Clearview Politics | CONFIRMED |
| 18 | Madagascar court orders arrest of ex-president | Reuters | CONFIRMED |
| 19 | Latin America bloc claims turn to head the UN | Reuters | REPORTED |
| 20 | Trump: Putin unlikely at G20; Lavrov to lead Russia | Reuters | REPORTED |
| 21 | Ethiopia approves constitutional overhaul | Meskerem | CONFIRMED |
| 22 | Hong Kong court jails Abby Choi killers for life | WH News | CONFIRMED |
| 23 | Seoul court cuts Yoon drone-case sentence to 23 years | Peter's World | CONFIRMED |
| 24 | PNG parliament rejects Bougainville independence | Peter's World | CONFIRMED |
| 25 | US employers cut 6,000 jobs in November | US Bureau of Labor Statistics | CONFIRMED |
| 26 | S&P 500 falls 1.47% as Nvidia delay hits tech | Reuters | CONFIRMED |
| 27 | Bitcoin breaks below $50,000 on quantum fears | Reuters | CONFIRMED |
| 28 | Fed seen certain to hike rates on Dec 8-9 | Reuters | SCHEDULED |
| 29 | India's central bank raises rates 50 basis points | One Turn | CONFIRMED |
| 30 | Lagarde chosen to lead World Economic Forum | One Turn | ANNOUNCED |
| 31 | Lula warns Mercosur partners over trade deals | One Turn | REPORTED |
| 32 | Billionaire count hits record 3,302, UBS says | UBS | REPORTED |
| 33 | OECD cuts Argentina 2026 growth forecast to 0.8% | Horizon | REPORTED |
| 34 | India-US trade talks restart, minister says | Inshorts | REPORTED |
| 35 | World Bank launches $5bn critical-minerals compact | Inshorts | ANNOUNCED |
| 36 | OpenAI falling behind Q4 revenue targets: WSJ | Wall Street Journal | REPORTED |
| 37 | WMO: this El Niño is the strongest on record | WMO | CONFIRMED |
| 38 | November first month 2°C above pre-industrial | Copernicus | CONFIRMED |
| 39 | 49% of Americans cut food or gas for healthcare | West Health-Gallup | REPORTED |
| 40 | US measles cases hit 6,943, highest since 1991 | NewKerala | REPORTED |
| 41 | At least 23 migrants die as boat sinks off Tunisia | Reuters | REPORTED |
| 42 | Wolbachia mosquitoes cut dengue 76% in Yogyakarta | Nature Medicine | REPORTED |
| 43 | Anthropic quantum algorithm sparks crypto alarm | Nature | REPORTED |
| 44 | Nepal confirms thousands more August flood deaths | WH News | REPORTED |
| 45 | Sindarov leads Gukesh 5.5-3.5 after Game 9 draw | NewKerala | CONFIRMED |
| 46 | McIlroy trails Niemann at Australian Open | BBC | REPORTED |

Market snapshot in the image: 5 December 2026 close, source Horizon.

## Licence

MIT — see `LICENSE`. The image and code are an entry to the make.fun bounty
linked at the top of this file.
