#!/bin/sh
# Execute INSIDE the Azure vm-app guest or pass through Azure Run Command.
# Example wrapper first line: export ST_ACCOUNT='<your-storage-account>'
# The script prints only status/body, never the managed identity token.
set -eu
: "${ST_ACCOUNT:?Set ST_ACCOUNT to the storage account name}"
python3 - <<'PY'
import json, os, urllib.parse, urllib.request, urllib.error
account = os.environ['ST_ACCOUNT']
query = urllib.parse.urlencode({'api-version': '2018-02-01', 'resource': 'https://storage.azure.com/'})
metadata = 'http://169.254.169.254/metadata/identity/oauth2/token?' + query
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
request = urllib.request.Request(metadata, headers={'Metadata': 'true'})
with opener.open(request, timeout=10) as response:
    token = json.load(response)['access_token']
url = f'https://{account}.blob.core.windows.net/lab/hello.txt'
request = urllib.request.Request(url, headers={'Authorization':'Bearer ' + token, 'x-ms-version':'2023-11-03'})
try:
    with opener.open(request, timeout=15) as response:
        print('HTTP', response.status)
        print(response.read().decode())
except urllib.error.HTTPError as error:
    print('HTTP', error.code)
    print(error.read().decode()[:600])
    raise SystemExit(1)
PY
