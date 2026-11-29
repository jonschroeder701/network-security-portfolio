# P09 — Administrative RADIUS transition and fallback

**Status as of October 18, 2026:** Configured and tested.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Move administrative authentication to new RADIUS infrastructure while retaining a controlled recovery path.

## My contribution

Created new RADIUS/authentication profiles, retained the old profiles, ordered an authentication sequence and assigned it to management authentication.

## Supported outcome

The migration/fallback configuration was tested successfully. The evidence does not enumerate every rejection, timeout or server-failure case.

## Engineering details

- Authentication servers, authentication profiles and the sequence are distinct configuration layers.
- New infrastructure was first in the sequence and the prior path second.
- This work intersects management addressing and source/return-route dependencies in P03.
- An explicit Access-Reject is not assumed to behave like an unreachable server.

## Remaining evidence

Need a failure-mode matrix with actual timeout, rejection and recovery results to claim universal fallback behavior.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
