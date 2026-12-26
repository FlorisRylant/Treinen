# doel: treinritten van de NMBS afleiden via de API
import requests
import xml.etree.ElementTree as ET
from mainFunctions import *

url_timetable = "https://api-management-opendata-production.azure-api.net/api/siri/feed/nmbssncb/estimated-timetable/" # xml
namespaces = {'siri': 'http://www.siri.org.uk/siri'}

# data ophalen
data = getUrl(url_timetable)

# xml-verwerking voor de ritten
root = getXML(data)
ritten = root.findall(".//siri:EstimatedVehicleJourney", namespaces)
print(f"{len(ritten)} ritten gevonden")

gepasseerd = dict() # om te onthouden hoe vaak er een trein langs is gereden
routes = dict() # dictionary met dicts met elk eindstation -> ID's, ritten komen vanzelf in twee richtingen voor, enkel id-deel van de lineref opslaan
# standaard lineRef: "BE:BMC:Line:gr_nmbssncb_{id}:"

for rit in ritten:
    #print("-"*100)
    stations = rit.findall(".//siri:EstimatedCall", namespaces)
    if len(stations) < 1: # voor als er geen stations gevonden worden (gebeurt soms)
        print(f"Raar probleem: {rit}")
    else:
        startStation = stations[0].find(f"siri:StopPointName", namespaces).text
        eindStation = stations[-1].find(f"siri:StopPointName", namespaces).text
        if isinstance(routes.get(startStation, 0), int): routes[startStation] = dict()
        routes[startStation][eindStation] = int(rit.find("siri:LineRef", namespaces).text[24:-1])
        print(f"{startStation:30} -> {eindStation:<30}: {routes[startStation][eindStation]}")
    for station in stations:
        gegevens = ["", "", ""]
        for i, thing in enumerate(["Order", "StopPointName", "StopPointRef"]):
            gegevens[i] = station.find(f"siri:{thing}", namespaces).text
        #print(f"{gegevens[0]:2}: {gegevens[1]:20} (id: {gegevens[2]})")
        gepasseerd[gegevens[1]] = gepasseerd.get(gegevens[1], 0) + 1

print("\n"*5)
printDict(routes)