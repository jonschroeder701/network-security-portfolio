# A healthy pool and a failed business request can coexist

This fictional review uses the service in [the listener example](virtual-service-intent.yaml). The original project involved URL formatting, expected response codes and WAF request sizes. The paths and messages below illustrate the investigation; they are not captured traffic.

| | Pool health | Client transaction |
| --- | --- | --- |
| Question | Can this pool member answer the configured monitor? | Can the client complete the operation the owner expects through the virtual service? |
| Example | A monitor requests `/health`; the backend returns the expected 200. | A client requests a report by region over HTTPS. The owner defines the expected status **and** the meaning of the body. |
| What success establishes | The configured health criterion passed for that member at that moment. | This particular request worked through the front door. Other inputs and origins still need their own tests. |

Example client request after TLS termination (ordinary dummy data):

```http
GET /v1/reports?region=west%20zone HTTP/1.1
Host: api.example.invalid
Accept: application/json
```

1. **Pin down the request.** Record the method, path shape, encoding, approximate body size, timestamp and expected behavior with the owner. Omit tokens, cookies and customer data.
2. **Find the last component to see it.** Match the transaction across the virtual service, WAF event and backend receipt using time and an available request identifier. Record “unknown” when correlation is incomplete. A response code alone cannot establish who generated it.
3. **Choose the fix that fits the evidence.** If a correctly formatted request works and the original did not, review the client formatting. If a valid request exceeds the configured inspection size, obtain the application's legitimate requirement and review that service's policy. If the backend received it and returned an unexpected result, involve the application owner before changing the WAF.
4. **Close with a transaction.** Repeat the owner-approved request and compare both status and application result. Recheck pool health separately. Record any remaining exception as open.

[Detailed design](engineering-notes.md) · [What was historically validated](validation.md)
