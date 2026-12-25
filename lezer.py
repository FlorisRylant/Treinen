import requests
import json
import xml.etree.ElementTree as ET

url_tripupdates = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/rt/trip-update/"
url_test = "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/static/"
url_timetable = "https://api-management-opendata-production.azure-api.net/api/siri/feed/nmbssncb/estimated-timetable/"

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

def printXML(d, indent=0):
    if indent > 2: return None
    for child in d:
        print("    "*indent, child.tag, child.attrib, child.text)
        printXML(child, indent+1)


xml_data = '<person><name>Tobias</name><age>25</age></person>'
root = ET.fromstring(data)

print(root.findall(".//siri:StopPointName", namespaces))
#printXML(root)