[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/A156413/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/A156413/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# Russian strikes kill 25 in Kyiv, damage German embassy

![World news poster for 5 December 2026](entry.png)

A one-page newspaper poster for Saturday, 5 December 2026. The lead story
is the Russian airstrikes on Kyiv that killed 25 people and damaged the
German embassy building in the city centre; the rest of the page covers
the deadly blast at Russia's Sarov nuclear research centre, Bitcoin's
sharp fall on an AI encryption alert, and the soft US November jobs report.

## The stories

- **Lead — Russian strikes on Kyiv kill 25, damage German embassy.**
  Russian airstrikes on Ukraine killed 25 people and damaged the German
  embassy building in downtown Kyiv, as attacks on the capital continued
  after the deadly mall strike of the previous days. Germany summoned
  Russia's ambassador over the damage. Sources: Jagran Josh, AFP.
- **Russia — Blast at Sarov nuclear centre kills five.** A munitions
  blast and fire at Russia's largest nuclear research centre in Sarov
  killed five personnel; officials said there was no radiation risk to
  the environment. Sources: Manila Times, Associated Press.
- **Markets — Bitcoin tumbles about 14% on AI encryption alert.** Crypto
  assets plunged after tech firms including OpenAI, Anthropic, Cloudflare
  and Google warned that AI could compromise today's standard encryption,
  urging a move to post-quantum cryptography as soon as possible.
  Sources: Reuters, Manila Times.
- **US economy — Jobs fall in November, unemployment 4%.** The US economy
  unexpectedly lost jobs in November while the unemployment rate fell to
  4%, complicating the Federal Reserve's rate-increase plans ahead of its
  December meeting. US consumer sentiment improved for a second straight
  month, to 55.7. Source: Reuters.

Also noted on the day: at least 62 people were killed in riots over Papua
self-rule in Indonesia; Kim Jong Un returned home after his first state
visit to China; the US Senate passed the bill to release more Epstein
files; and the US Army prepared to carry out its first execution in 65
years at Fort Hood. Sources: Al Jazeera, Reuters, Manila Times.

## How it was made

- `entry.png` (1024x1024) is an AI-generated newspaper poster for the
  day's news, resized and palette-quantized locally with Pillow to keep
  it compact while the masthead, headline and captions stay legible.
- `main.py` (standard library only) validates the poster — PNG magic,
  IHDR size 1024x1024, 8-bit palette/RGB/RGBA, IEND trailer — then copies
  it to `MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png` with mode
  0644 and byte-identical contents. Run it with `python3 -P -s main.py`.

## Licence

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205).
Try make.fun yourself: https://make.fun/?ref=vr99z7h1
