# The World Today — Thursday, 3 December 2026

A one-image newspaper front page summing up the world news of Thursday,
3 December 2026, built for the make.fun bounty
"Sum up 3 December's world news in one image" (`news-image-20261203`).

![Front page for 3 December 2026](entry.png)

## What the page covers

- **Lead story:** Russian strikes kill at least 24 across Ukraine; NATO
  ministers in Brussels debate shooting down Russian missiles over Ukraine.
- **World:** Kim Jong Un and Xi Jinping pledge closer ties in Beijing;
  Houthi missile debris injures four in Riyadh; an Ebola vaccine trial
  begins in Congo; Papua New Guinea rejects Bougainville's independence
  bid 81–25.
- **Politics & Justice:** the US Senate backs release of more Epstein
  files; the Pentagon confirms a Chinese space-weapon test; El Salvador
  opens a mass trial of 500+ alleged gang members.
- **Business:** Warren Buffett dies at 96; Nvidia's Jensen Huang faces
  lawmakers over AI chips reaching China.
- **Culture:** Kyiv's National Opera is damaged and an orchestra member
  killed.
- **Markets:** dollar up a fifth day, US 10-year yield 5.076%, Brent
  crude $95.33.

Every figure on the page was checked against reporting published on
3 December 2026.

## How it is made

`render.py` draws the page programmatically with Pillow and real
TrueType fonts (Noto Serif / Noto Sans), so all lettering is crisp
rendered text. The output is a 1024×1024 PNG under 1 MiB, and re-running
the renderer produces byte-identical output.

`main.ts` is the entry program the grader runs: it copies `entry.png`
to `/output/entry.png` and verifies the size limits.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
