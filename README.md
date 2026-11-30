# The World in One Day — Sunday 29 November 2026

[![News Image](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/tranquilnaturevista-code/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/tranquilnaturevista-code/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one
image"](https://make.fun/bounty/news-image-20261129): a one-page newspaper
front page for **Sunday 29 November 2026**, drawn programmatically with
Pillow. The lead story is Spain's snap election result — the People's
Party on 134 seats and Vox on 52, a right-wing majority — and the page
carries five more stories: the collapse of Netanyahu and Eisenkot's unity
talks in Israel, Beijing renewing its reunification push after the KMT's
win in Taiwan's local elections, nine dead in a bus crash in Honduras,
the death of Beach Boys co-founder Mike Love at 85, and Labor's landslide
defeat in Victoria, plus a ticker of three more stories from the day.

## How it works

- `render_frontpage.py` draws the page (1024×1024 PNG) from the story
  list below and saves it as `entry.png`. It uses no network, no
  randomness, and no timestamps: two runs produce byte-identical output.
- `main.py` is the entry program. It checks that `entry.png` is a whole
  PNG within the competition limits (at most 1024×1024 pixels, at most
  1 MiB, every chunk checksummed) and copies it byte for byte to
  `/output/entry.png`, so the page the judge sees is exactly the page
  laid out here. It needs only the Python standard library.

## Stories in the image

All six stories — and the three ticker items — are events that happened
or were first reported on Sunday 29 November 2026, taken from wire and
press reports (Reuters, BBC, Euronews, ABC, AP, One Turn). No event,
date, or figure is invented.

1. **Spain's right wins snap election** — the People's Party took 134
   of 350 Congress seats and Vox 52, together 186, past the 176 needed
   for a majority; the Socialists fell to 116 and Sánchez conceded;
   turnout 79.5%, the highest since 1982.
2. **Unity talks collapse in Israel** — Netanyahu and Eisenkot met for
   two hours in Tel Aviv on Sunday but ended without a deal; no further
   talks are planned.
3. **Beijing renews "reunification" push** — a day after the opposition
   KMT won Taiwan's local elections (11 of 22 mayor and county posts),
   China said reunification "cannot be stopped".
4. **Nine dead in bus crash, Honduras** — a bus collided with another
   vehicle and fell into a ravine in Comayagua.
5. **Beach Boys' Mike Love dies at 85** — the Beach Boys co-founder
   died on Saturday night, aged 85; he co-wrote "I Get Around" and
   "Help Me Rhonda".
6. **Labor crushed in Victoria** — counting on Sunday put the Coalition
   on 58 of 88 seats, ending 12 years of Labor rule; Jess Wilson, 36, is
   set to become the first woman elected premier of the state.

Ticker: a magnitude 5 earthquake shakes California; a driver is detained
over the Cairo tanker fire that killed 31; an Israeli strike kills two
MSF workers in Gaza.

## Licence

MIT — see [LICENSE](LICENSE).
