# Offline Explicit Proxy egress example

The JSON is a newly generated normalized fixture with 15 fictional locations and 30 TEST-NET active egress addresses. It is not the original vendor API schema or production response. Other categories are included to test category isolation.

The PowerShell script reads a local fixture and exports active egress values. It does not contact an API, request a key or update a destination allowlist. Read its parameters before running. PowerShell execution was unavailable in this build; the source was inspected and the JSON/category contract was checked independently in Python.

Historical API execution and one browser verification are documented in P08. This new parser is not claimed as the author's original production code.
