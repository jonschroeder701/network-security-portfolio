# Sanitization and public-data boundaries

[Address register](ADDRESSING.md) · [Validation report](VALIDATION.md)

## Public content

The source summaries were already substantially sanitized. This build additionally removed the JSON subject's personal name and exact event timestamps, used functional names throughout new examples and excluded raw source documents/exports. Public P and SC labels are local evidence identifiers, not original ticket numbers.

| Sensitive material | Public treatment |
|---|---|
| People, employers, customers, internal site/project labels | Role terms, generic environments and dc-a/dc-b/site labels |
| Original IPs, prefixes, DNS names and device names | Omitted from narrative; internally consistent synthetic networks/functional hostnames in examples |
| Ticket numbers, task/sys IDs, tenant IDs, message IDs and private links | Portfolio-local SC/P labels; no private linking map |
| Passwords, tokens, keys, certificates, assertions and packet payloads | Excluded; no realistic replacement secrets |
| Serials, MACs, rack/PDU positions and circuit/account IDs | Excluded or generalized to functional relationships |
| Commercial amounts, contract-specific details and customer topology | Excluded; engineering scale retained only where useful |
| Screenshots, recordings, workbooks and production configuration exports | Not bundled; selected technical conclusions are documented |

## Network substitution rules

Use a consistent map for all dependent representations within a future imported example. Preserve masks, subnet membership, gateway/host relationships, overlap/non-overlap, route scope, NAT direction, DNS references, and source/destination roles. Do not merely replace every address with a random value or turn a network address into a host.

No real-to-fictional mapping is included. New fixtures use the register in ADDRESSING.md rather than claiming to be mechanically transformed full production exports. TEST-NET external addresses and example.net names illustrate relationships and do not provide working Internet endpoints. Private examples can only function in an isolated lab where interfaces, routing, services and name resolution are deliberately created.

Unknown source settings stay unknown. Synthetic role allocations, fixture values and new code are explicitly labeled. Examples do not retain old credentials, real issuer metadata, public source allowlists or exact customer ACLs.

## Automated checks and limits

The validator checks all approved text formats, common secret/source-ID patterns, IPv4 values against the synthetic register and documented software literals, local links/anchors, JSON, project coverage and the structured ledger. The final review also checks source identity strings privately. It is a focused publication check, not a guarantee against every re-identification risk or a scan of future Git history.

Add only approved generated files to a new repository. Never commit raw evidence and rely on deleting it later. Keep publication scope intentional as new material is added.
