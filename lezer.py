import requests
import json
import xml.etree.ElementTree as ET

url_tripupdates = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/rt/trip-update/" # json
url_test = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/static/" # wat de hellie is dit datatype
url_timetable = "https://api-management-opendata-production.azure-api.net/api/siri/feed/nmbssncb/estimated-timetable/" # xml

namespaces = {
    'siri': 'http://www.siri.org.uk/siri'
}

antwoord = requests.get(url_timetable)
print(f"Antwoordstatus: {antwoord.status_code}")
data = antwoord.content

def printDict(d, indent=0):
    for k in d:
        print(" "*indent, k)
        if isinstance(d[k], dict):
            printDict(d[k], indent+4)
        else:
            print(" "*indent + "    " + str(d[k]))


# xml-verwerking voor de tijden
xml_data = '<person><name>Tobias</name><age>25</age></person>'
root = ET.fromstring(data)

print(root.findall(".//siri:StopPointName", namespaces))
