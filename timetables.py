# doel: treinritten van de NMBS afleiden via de API
import requests
import xml.etree.ElementTree as ET

url_timetable = "https://api-management-opendata-production.azure-api.net/api/siri/feed/nmbssncb/estimated-timetable/" # xml
namespaces = {'siri': 'http://www.siri.org.uk/siri'}

# data ophalen
antwoord = requests.get(url_timetable)
print(f"Antwoordstatus: {antwoord.status_code}")
data = antwoord.content

# xml-verwerking voor de ritten
xml_data = '<person><name>Tobias</name><age>25</age></person>'
root = ET.fromstring(data)
ritten = root.findall(".//siri:EstimatedVehicleJourney", namespaces)
print(f"{len(ritten)} ritten gevonden")

gepasseerd = dict()

for rit in ritten:
    print("-"*100)
    stations = rit.findall(".//siri:EstimatedCall", namespaces)
    for station in stations:
        gegevens = ["", "", ""]
        for i, thing in enumerate(["Order", "StopPointName", "StopPointRef"]):
            gegevens[i] = station.find(f"siri:{thing}", namespaces).text
        print(f"{gegevens[0]:2}: {gegevens[1]:20} (id: {gegevens[2]})")
        gepasseerd[gegevens[1]] = gepasseerd.get(gegevens[1], 0) + 1

print("\n"*5)
sortedStations = sorted(gepasseerd, key=lambda v: gepasseerd[v])
l = len(sortedStations)
for i, station in enumerate(sortedStations):
    print(f"{l-i:3}e plaats: {gepasseerd[station]:3} keer gepasseerd: {station}")