import requests
import json

antwoord = requests.get("https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/rt/trip-update/")
print(f"Antwoordstatus: {antwoord.status_code}")
data = antwoord.content

def printDict(d, indent=0):
    for k in d:
        print(" "*indent, k)
        if isinstance(d[k], dict):
            printDict(d[k], indent+4)
        else:
            print(" "*indent + "    " + str(d[k]))

gegevens = json.loads(data)
print(json.dumps(gegevens, indent="  "))