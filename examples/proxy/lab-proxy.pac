// New synthetic teaching fixture. No proxy or DNS service is provisioned.
function FindProxyForURL(url, host) {
    host = host.toLowerCase().replace(/\.$/, '');
    var proxy = 'PROXY proxy.example.net:8080';
    if (host === 'localhost' || host === '127.0.0.1' || host === '::1') return 'DIRECT';
    if (host === 'corp.example.net' || dnsDomainIs(host, '.corp.example.net')) return proxy;
    // Only this explicitly modeled home LAN is a DIRECT exception.
    // All corporate/lab private prefixes and unmatched destinations use the proxy.
    var literalV4 = /^(?:\d{1,3}\.){3}\d{1,3}$/.test(host);
    if (literalV4 && isInNet(host, '192.168.50.0', '255.255.255.0')) return 'DIRECT';
    return proxy;
}
