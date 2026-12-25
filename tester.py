import urllib.request, json

try:
    url = "https://api-management-opendata-production.azure-api.net/api/netex/feed/nmbssncb/static/"

    hdr ={
    # Request headers
    'Cache-Control': 'no-cache',
    'bmc-partner-key': '••••••••••••••••••••••••••••••••',
    }

    req = urllib.request.Request(url, headers=hdr)

    req.get_method = lambda: 'HEAD'
    response = urllib.request.urlopen(req)
    print(response.getcode())
    print(response.read())
except Exception as e:
    print(e)