#!/usr/bin/env python3
"""Network analysis of the wikilink graph in content/.

Builds two directed graphs with NetworkX:

1. Link graph: every [[wikilink]] in note A that resolves to note B is an edge A -> B,
   as Obsidian and Quartz see it. Used for node and edge counts, broken links and orphans.
2. Transmission graph: system nodes only (the index, playbooks and this methodology page
   are excluded), built from links in each note's "## Transmission" section and oriented
   by causal direction. A link on a line that begins with "- ←" in note X names a driver
   of X, so the edge runs driver -> X. Every other transmission link runs X -> target.
   Links in reference sections (segments, components, series maps, data) are left out.

The methodology page is a link target but its own links are not parsed, so the analysis
does not depend on its previous output.

Centrality metrics are computed on the transmission graph. The script writes
content/Methodology-and-Network-Metrics.md and prints an audit summary.

Usage: python3 scripts/analyse_graph.py
"""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUTPUT_STEM = "Methodology-and-Network-Metrics"
OUTPUT = CONTENT / f"{OUTPUT_STEM}.md"
NAVIGATION = {"index", OUTPUT_STEM}

WIKILINK = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
INCOMING_LINE = re.compile(r"^\s*-\s*←")
SECTION = re.compile(r"^##\s+(.*)$")


def read_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER.match(text)
    fields: dict[str, str] = {}
    if not match:
        return fields
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def load_notes() -> dict[str, dict]:
    notes: dict[str, dict] = {}
    for path in sorted(CONTENT.rglob("*.md")):
        stem = path.stem
        if stem == OUTPUT_STEM:
            continue
        if stem in notes:
            sys.exit(f"Duplicate note name breaks shortest-path links: {stem}")
        text = path.read_text(encoding="utf-8")
        meta = read_frontmatter(text)
        body = FRONTMATTER.sub("", text, count=1)
        notes[stem] = {
            "path": path.relative_to(CONTENT).as_posix(),
            "title": meta.get("title", stem),
            "category": meta.get("category", "Uncategorised"),
            "body": body,
        }
    return notes


def resolve(target: str, notes: dict[str, dict]) -> str | None:
    target = target.strip()
    stem = target.split("/")[-1]
    if stem.endswith(".md"):
        stem = stem[:-3]
    if stem in notes or stem == OUTPUT_STEM:
        return stem
    return None


def build_graphs(notes: dict[str, dict]):
    link_graph = nx.DiGraph()
    tx_graph = nx.DiGraph()
    broken: list[tuple[str, str]] = []

    link_graph.add_node(OUTPUT_STEM)
    for stem, note in notes.items():
        link_graph.add_node(stem)
        is_system = stem not in NAVIGATION and note["category"] != "Playbook"
        if is_system:
            tx_graph.add_node(stem)
        section = ""
        for line in note["body"].splitlines():
            heading = SECTION.match(line)
            if heading:
                section = heading.group(1).strip().lower()
            incoming = bool(INCOMING_LINE.match(line))
            for raw in WIKILINK.findall(line):
                target = resolve(raw, notes)
                if target is None:
                    broken.append((stem, raw))
                    continue
                if target == stem:
                    continue
                link_graph.add_edge(stem, target)
                target_is_system = (
                    target not in NAVIGATION and notes[target]["category"] != "Playbook"
                )
                if is_system and target_is_system and section == "transmission":
                    if incoming:
                        tx_graph.add_edge(target, stem)
                    else:
                        tx_graph.add_edge(stem, target)
    return link_graph, tx_graph, broken


def label(stem: str, notes: dict[str, dict]) -> str:
    return f"[[{stem}]]"


def main() -> None:
    notes = load_notes()
    link_graph, tx, broken = build_graphs(notes)

    no_inbound = sorted(n for n in link_graph if link_graph.in_degree(n) == 0 and n != "index")
    isolated = sorted(n for n in link_graph if link_graph.degree(n) == 0)

    betweenness = nx.betweenness_centrality(tx, normalized=True)
    in_deg = dict(tx.in_degree())
    out_deg = dict(tx.out_degree())

    undirected = tx.to_undirected()
    articulation = sorted(nx.articulation_points(undirected))
    components = nx.number_weakly_connected_components(tx)
    largest_scc = max(nx.strongly_connected_components(tx), key=len)
    density = nx.density(tx)

    ranked = sorted(tx.nodes, key=lambda n: (-betweenness[n], -(in_deg[n] + out_deg[n]), n))
    top10 = ranked[:10]
    top_out = sorted(tx.nodes, key=lambda n: (-out_deg[n], n))[:5]
    top_in = sorted(tx.nodes, key=lambda n: (-in_deg[n], n))[:5]
    bottlenecks = sorted(
        (n for n in tx.nodes if in_deg[n] + out_deg[n] > 0),
        key=lambda n: (-(betweenness[n] / (in_deg[n] + out_deg[n])), n),
    )[:5]

    # Betweenness share by category
    cat_share: dict[str, float] = defaultdict(float)
    total_bc = sum(betweenness.values()) or 1.0
    for n, value in betweenness.items():
        cat_share[notes[n]["category"]] += value / total_bc

    # Propagation from the Federal Reserve
    origin = "Federal Reserve"
    reach = nx.single_source_shortest_path_length(tx, origin) if origin in tx else {}
    reach_by_cat: dict[str, list[int]] = defaultdict(list)
    for n, d in reach.items():
        if n != origin:
            reach_by_cat[notes[n]["category"]].append(d)
    probes = [
        "Commercial Banks",
        "Hedge Funds",
        "Private Credit",
        "Foreign Exchange Markets",
        "Real Disposable Income",
        "Subscription and Streaming Churn",
        "Advertising Spend Cyclicality",
    ]
    paths = {}
    for p in probes:
        if p in tx and origin in tx and nx.has_path(tx, origin, p):
            paths[p] = nx.shortest_path(tx, origin, p)

    # Category mixing (edges that cross layers)
    cross = sum(
        1 for u, v in tx.edges if notes[u]["category"] != notes[v]["category"]
    )

    # ---------- Write methodology page ----------
    lines: list[str] = []
    w = lines.append
    w("---")
    w('title: "Methodology and Network Metrics"')
    w('category: "Playbook"')
    w("tags: [methodology, network-analysis, networkx]")
    w("---")
    w("")
    w(
        "This page describes how the graph was assembled and reports its structure as "
        "measured with the Python library NetworkX. It is rebuilt by running "
        "`scripts/analyse_graph.py` after content changes."
    )
    w("")
    w("## Method")
    w("")
    w("1. **Parsing.** Every Markdown note in `content/` is read and each `[[wikilink]]` is "
      "resolved by file name, matching Quartz's shortest-path rule.")
    w("2. **Link graph.** Each resolved link from note A to note B is a directed edge A → B. "
      "This graph is used for counts, broken links and orphan checks.")
    w("3. **Transmission graph.** The landing page, the playbooks and this page are removed, "
      "leaving system nodes only. Edges are then oriented by causal direction: a link on a "
      "line marked `←` names a driver, so the edge runs from the driver to the note; every "
      "other link runs from the note to its target.")
    w("4. **Metrics.** In-degree counts the drivers of a node; out-degree counts the nodes it "
      "drives. Betweenness centrality is the share of shortest directed paths between all "
      "other pairs that pass through a node, normalised to the range 0–1. Articulation "
      "points are nodes whose removal disconnects the undirected graph.")
    w("5. **Limits.** Edges are unweighted, so a weak channel counts as much as a strong one. "
      "Centrality reflects the structure of the graph as written, not measured flows of funds.")
    w("")
    w("## Summary")
    w("")
    w("| Measure | Link graph | Transmission graph |")
    w("| ------- | ---------- | ------------------ |")
    w(f"| Nodes | {link_graph.number_of_nodes()} | {tx.number_of_nodes()} |")
    w(f"| Directed edges | {link_graph.number_of_edges()} | {tx.number_of_edges()} |")
    w(f"| Weakly connected components | {nx.number_weakly_connected_components(link_graph)} | {components} |")
    w(f"| Density | {nx.density(link_graph):.3f} | {density:.3f} |")
    w(f"| Largest strongly connected component | — | {len(largest_scc)} nodes |")
    w(f"| Cross-layer edges | — | {cross} of {tx.number_of_edges()} |")
    w(f"| Broken links | {len(broken)} | — |")
    w(f"| Notes without inbound links (excluding index) | {len(no_inbound)} | — |")
    w("")
    w("## Top 10 nodes by betweenness centrality")
    w("")
    w("| Rank | Node | Category | In-degree | Out-degree | Betweenness |")
    w("| ---- | ---- | -------- | --------- | ---------- | ----------- |")
    for i, n in enumerate(top10, 1):
        w(f"| {i} | {label(n, notes)} | {notes[n]['category']} | {in_deg[n]} | {out_deg[n]} | {betweenness[n]:.3f} |")
    w("")
    w("## Structural roles")
    w("")
    w("- **Transmission hubs (highest out-degree):** " + ", ".join(f"{label(n, notes)} ({out_deg[n]})" for n in top_out) + ".")
    w("- **Convergence points (highest in-degree):** " + ", ".join(f"{label(n, notes)} ({in_deg[n]})" for n in top_in) + ".")
    w("- **Bridge nodes (highest betweenness):** " + ", ".join(label(n, notes) for n in top10[:5]) + ".")
    w("- **Bottlenecks (highest betweenness per link):** " + ", ".join(label(n, notes) for n in bottlenecks) + ".")
    if articulation:
        w("- **Articulation points:** " + ", ".join(label(n, notes) for n in articulation) + ".")
    else:
        w("- **Articulation points:** none; every node has an alternative route.")
    w("")
    w("### Share of total betweenness by layer")
    w("")
    w("| Layer | Share |")
    w("| ----- | ----- |")
    for cat, share in sorted(cat_share.items(), key=lambda kv: -kv[1]):
        w(f"| {cat} | {share:.0%} |")
    w("")
    w("## Propagation from the Federal Reserve")
    w("")
    if reach:
        w(f"The Federal Reserve reaches {len(reach) - 1} of {tx.number_of_nodes() - 1} other system "
          "nodes along directed paths. Minimum number of steps by layer:")
        w("")
        w("| Layer | Nodes reached | Fewest steps | Median steps |")
        w("| ----- | ------------- | ------------ | ------------ |")
        for cat, ds in sorted(reach_by_cat.items(), key=lambda kv: (min(kv[1]), kv[0])):
            ds_sorted = sorted(ds)
            median = ds_sorted[len(ds_sorted) // 2]
            w(f"| {cat} | {len(ds)} | {min(ds)} | {median} |")
        w("")
        w("Shortest directed paths to selected nodes:")
        w("")
        for target, path in paths.items():
            w(f"- {' → '.join(label(n, notes) for n in path)}")
    w("")
    w("## Interpretation")
    w("")

    def route(target: str) -> str:
        path = paths.get(target)
        return " → ".join(label(n, notes) for n in path) if path else "no directed route"

    def steps(target: str) -> str:
        path = paths.get(target)
        return str(len(path) - 1) if path else "n/a"

    b1, b2, b3 = top10[0], top10[1], top10[2]
    w(
        f"Betweenness is concentrated in a small set of nodes. {label(b1, notes)}, "
        f"{label(b2, notes)} and {label(b3, notes)} lie on the largest shares of shortest "
        "directed paths, so a shock is most likely to pass through them on its way between "
        "layers. Market mechanisms hold "
        f"{cat_share.get('Market Mechanism', 0):.0%} of total betweenness: rates, funding and "
        "collateral markets are the connective tissue between institutions."
    )
    w("")
    w(
        f"**Into banking.** The shortest route to commercial banks takes {steps('Commercial Banks')} "
        f"steps: {route('Commercial Banks')}. Policy reaches banks first through reserve supply and "
        "funding costs; Basel III nodes act on this route as constraints rather than origins, "
        "deciding how much of a funding shock becomes a credit-supply shock."
    )
    w("")
    w(
        f"**Into non-banks.** Hedge funds are {steps('Hedge Funds')} steps away "
        f"({route('Hedge Funds')}) and private credit {steps('Private Credit')} "
        f"({route('Private Credit')}). The decisive mechanism is collateral: repo haircuts, "
        "margin and prime brokerage turn price moves into immediate cash demands, and stress "
        "returns to sovereign and credit markets through forced sales."
    )
    w("")
    w(
        f"**Into the real economy and the consumer.** Real disposable income is "
        f"{steps('Real Disposable Income')} steps away ({route('Real Disposable Income')}); "
        f"subscription churn {steps('Subscription and Streaming Churn')} and advertising budgets "
        f"{steps('Advertising Spend Cyclicality')}. The longer paths pass through inflation, "
        "income, labour slack and credit availability. They are consistent with the long and "
        "variable lags of monetary policy and with consumer and media indicators reacting later "
        "than market-based measures."
    )
    w("")
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ---------- Console audit ----------
    print(f"Link graph: {link_graph.number_of_nodes()} nodes, {link_graph.number_of_edges()} edges")
    print(f"Transmission graph: {tx.number_of_nodes()} nodes, {tx.number_of_edges()} edges")
    print(f"Broken links: {len(broken)}")
    for src, tgt in broken:
        print(f"  {src} -> [[{tgt}]]")
    print(f"Notes without inbound links (excluding index): {len(no_inbound)} {no_inbound}")
    print(f"Isolated notes: {isolated}")
    print(f"Articulation points: {articulation}")
    print("Top 10 by betweenness:")
    for i, n in enumerate(top10, 1):
        print(f"  {i:2}. {n:45} in={in_deg[n]:2} out={out_deg[n]:2} bc={betweenness[n]:.3f}")
    print(f"Category counts: {dict(Counter(n['category'] for n in notes.values()))}")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
