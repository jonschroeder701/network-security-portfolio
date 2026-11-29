// Offline tests of the reconstructed PAC's ordering and boundary behavior.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
function ipv4(s) {
  const parts=s.split('.');
  if(parts.length!==4 || parts.some(p=>!/^\d+$/.test(p) || +p>255)) throw new Error('Bad IPv4');
  return parts.reduce((v,p)=>(v*256 + Number(p))>>>0,0);
}
const ctx={
  dnsDomainIs:(host,domain)=>host.endsWith(domain),
  isInNet:(host,network,mask)=>((ipv4(host)&ipv4(mask))>>>0)===((ipv4(network)&ipv4(mask))>>>0)
};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname,'../resources/examples/proxy/lab-proxy.pac'),'utf8'),ctx);
const tests=[
  ['localhost','DIRECT'], ['127.0.0.1','DIRECT'], ['::1','DIRECT'],
  ['APP.CORP.EXAMPLE.NET.','PROXY proxy.example.net:8080'],
  ['corp.example.net','PROXY proxy.example.net:8080'],
  ['10.62.3.20','PROXY proxy.example.net:8080'],
  ['10.63.0.21','PROXY proxy.example.net:8080'],
  ['10.60.0.21','PROXY proxy.example.net:8080'],
  ['10.80.10.20','PROXY proxy.example.net:8080'],
  ['10.81.12.21','PROXY proxy.example.net:8080'],
  ['10.82.30.20','PROXY proxy.example.net:8080'],
  ['192.168.50.20','DIRECT'],
  ['billing-qa.example.net','PROXY proxy.example.net:8080'],
  ['203.0.113.1','PROXY proxy.example.net:8080'],
  ['corp.example.net.untrusted.example.net','PROXY proxy.example.net:8080']
];
for(const [host,expected] of tests) {
  assert.equal(ctx.FindProxyForURL('https://'+host+'/',host),expected,host);
}
console.log(`PASS: ${tests.length} PAC ordering and path cases; no DNS or network calls.`);
