# Architecture diagrams

- [`hub-spoke.svg`](hub-spoke.svg) — rendered, public-safe network diagram (viewable directly in GitHub).
- [`hub-spoke.dot`](hub-spoke.dot) — Graphviz source for the SVG.
- [`hub-spoke.mmd`](hub-spoke.mmd) — Mermaid diagram source, convenient for GitHub and Markdown.
- [`storage-flow.mmd`](storage-flow.mmd) — DNS/managed-identity/Blob sequence.
- [`vpn-bgp.mmd`](vpn-bgp.mmd) — quota-adapted Day 9 VPN architecture (control plane only at right).

Render the Graphviz source locally with `dot -Tsvg hub-spoke.dot -o hub-spoke.svg`. Labels use private example addresses and omit subscription and public account identifiers.
