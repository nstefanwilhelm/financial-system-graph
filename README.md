# Global Financial System Graph

A structural graph of how monetary, credit and liquidity shocks travel through central banks, regional Federal Reserve Banks, commercial and investment banks, non-bank intermediaries, markets, Basel III regulation and the consumer economy. Each node states its causal links and the public FRED series that measure it.

Published with [Quartz 4](https://quartz.jzhao.xyz/) at
https://nstefanwilhelm.github.io/financial-system-graph

## Structure

| Path | Contents |
| ---- | -------- |
| `content/` | Published notes (one Markdown file per node) |
| `content/Playbooks/` | Repeatable desk workflows |
| `scripts/analyse_graph.py` | NetworkX analysis; regenerates `content/Methodology-and-Network-Metrics.md` |
| `quartz.config.ts`, `quartz.layout.ts` | Site configuration and layout |
| `.github/workflows/deploy.yml` | Builds and deploys to GitHub Pages on pushes to `main` |

## Local use

```bash
npm ci
python3 -m pip install networkx
python3 scripts/analyse_graph.py
npx quartz build --serve
```

## Notes

Terminal function references represent conceptual analytical workflow sequences mapped to public FRED data proxies. No proprietary data is reproduced.

Site framework: Quartz, MIT licence (see `LICENSE.txt`).
