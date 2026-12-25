import requests
import json

url_tripupdates = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/rt/trip-update/"
url_test = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/static/"

antwoord = requests.get(url_test)
print(f"Antwoordstatus: {antwoord.status_code}")
data = antwoord.content

def printDict(d, indent=0):
    for k in d:
        print(" "*indent, k)
        if isinstance(d[k], dict):
            printDict(d[k], indent+4)
        else:
            print(" "*indent + "    " + str(d[k]))

print(data)
#gegevens = json.loads(data)
#print(json.dumps(gegevens, indent="  "))