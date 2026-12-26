# doel: treinritten van de NMBS afleiden via de API
import requests
import xml.etree.ElementTree as ET
from mainFunctions import *

url_timetable = "https://api-management-opendata-production.azure-api.net/api/siri/feed/nmbssncb/estimated-timetable/" # xml
namespaces = {'siri': 'http://www.siri.org.uk/siri'}
# timetables info:
# https://transmodel-cen.eu/index.php/siri/
#   xml-bestand met een berg ritten (paar honderd) en voor de tags staat steeds 'http://www.siri.org.uk/siri' (vandaar de namespace)
#   elke rit zit in een <EstimatedVehicleJourney>-object
#   elke rit bestaat uit <EstimatedCalls> met steeds stationinfo, en vanvoor wat algemene info
#   rit-ID: "BE:BMC:Line:gr_nmbssncb_{id}:"
#   hoeveel ritten er worden weergegeven is nog niet helemaal duidelijk
#   Essen-Grens komt overeen met Roosendaal

# om een samenvatting te krijgen
def lineOverview(line, nmsp:dict=namespaces) -> tuple:
    stations = line.findall(".//siri:EstimatedCall", nmsp)
    if len(stations) < 1: # voor als er geen stations gevonden worden (gebeurt soms)
        raise IndexError(f"Geen stations: {stations}")
    else:
        startStation = stations[0].find(f"siri:StopPointName", nmsp).text
        eindStation = stations[-1].find(f"siri:StopPointName", nmsp).text
        id = int(line.find("siri:LineRef", nmsp).text[24:-1])
        return (startStation, eindStation, id)

# data ophalen
data = getUrl(url_timetable)
ritten = getXML(data).findall(".//siri:EstimatedVehicleJourney", namespaces)
print(f"{len(ritten)} ritten gevonden")

gepasseerd = dict() # om te onthouden hoe vaak er een trein langs is gereden
routes = dict() # dictionary met dicts met elk eindstation -> ID's, ritten komen vanzelf in twee richtingen voor, enkel id-deel van de lineref opslaan

for rit in ritten:
    #print("-"*100)
    stations = rit.findall(".//siri:EstimatedCall", namespaces)
    synopsis = lineOverview(rit)
    
    if isinstance(routes.get(synopsis[0], 0), int): routes[synopsis[0]]=dict()
    routes[synopsis[0]][synopsis[1]] = synopsis[2]

    for station in stations:
        gegevens = ["", "", ""]
        for i, thing in enumerate(["Order", "StopPointName", "StopPointRef"]):
            gegevens[i] = station.find(f"siri:{thing}", namespaces).text
        #print(f"{gegevens[0]:2}: {gegevens[1]:20} (id: {gegevens[2]})")
        gepasseerd[gegevens[1]] = gepasseerd.get(gegevens[1], 0) + 1

print("\n"*5)
printDict(routes)