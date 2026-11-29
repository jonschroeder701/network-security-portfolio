# Meaningful offline checks

Run `python -m unittest discover -s tests -v` from the root. Tests exercise missing stock data, invalid reservations, counter reset/gaps, duplicate timestamps, merge order/missing scope, network membership/overlap and egress category selection. `node tools/test_pac.js` verifies PAC precedence separately.

Passing tests establishes only these offline behaviors and document integrity. It does not validate real network devices, vendor compatibility, production policy or application acceptance.
