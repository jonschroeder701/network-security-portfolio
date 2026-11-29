# Layered acceptance record

| Layer | Expected result | Actual evidence | Outcome |
|---|---|---|---|
| DNS | Intended name/address | Not captured | Unknown |
| Routing | Forward and return path | Not captured | Unknown |
| TCP / transport | Intended listener | Not captured | Unknown |
| TLS | Valid chain/name/trust | Not captured | Unknown |
| WAF / proxy | Approved behavior | Not captured | Unknown |
| Authentication | Correct identity and role | Not captured | Unknown |
| Business operation | Owner-confirmed transaction | Not captured | Unknown |
| Negative access | Unapproved scope denied | Not captured | Unknown |
| HA / recovery | Approved failure behavior | Not captured | Unknown |

A 401/404 response or TCP connect is evidence at its layer, not a successful business operation.
