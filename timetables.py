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
def lineOverview(line, nsp:dict=namespaces) -> tuple:
    stations = line.findall(".//siri:EstimatedCall", nsp)
    if len(stations) < 1: # voor als er geen stations gevonden worden (gebeurt soms)
        raise IndexError(f"Geen stations: {stations}")
    else:
        startStation:str = stations[0].find(f"siri:StopPointName", nsp).text
        eindStation:str = stations[-1].find(f"siri:StopPointName", nsp).text
        id:int = int(line.find("siri:LineRef", nsp).text[24:-1])
        return (startStation, eindStation, id)

class Station:
    def __init__(self, stationXML, nsp:dict=namespaces):
        self.__name:str = stationXML.find("siri:StopPointName", nsp).text
        self.__code:str = stationXML.find("siri:StopPointRef", nsp).text
        self.__id:str = self.__code.split("nmbssncb_")[-1]

    def __str__(self): return f"{self.__name:20}: {self.__id}"
    def __repr__(self): return f"Station: {self.__name}, {self.__code}"

    def __eq__(self, other):
        if isinstance(other, Station): return repr(self) == repr(other)
        if isinstance(other, str): return other in [self.__name, self.__code, self.__id]
        raise TypeError(f"Can't compare {type(other)} to <Station> type")


class Route:
    def __init__(self, routeXML, nsp:dict=namespaces):
        data = routeXML.findall(".//siri:EstimatedCall", nsp)
        self.__stations = []
        self.__synopsis = ("", "", 0)
        try:
            self.__synopsis = lineOverview(routeXML, nsp)
        except IndexError as e:
            print(e)
            print("--"*50)
        for d in data:
            self.__stations.append(Station(d, nsp))

    def __str__(self):
        out = f"Route {self.__synopsis[0]:25} -> {self.__synopsis[1]}\nID: {self.__synopsis[2]}\n    "
        for s in self.__stations:
            out += str(s) + "\n    "
        return out[:-3]

    def __repr__(self): return f"Route: {self.__synopsis}"

    def __eq__(self, other):
        if isinstance(other, Route): return str(self) == str(other)
        if isinstance(other, int): return self.__synopsis[2] == other # zelfde id
        raise TypeError(f"Can't compare {type(other)} to <Route> type")


# data ophalen
data = getUrl(url_timetable)
ritten = getXML(data).findall(".//siri:EstimatedVehicleJourney", namespaces)
print(f"{len(ritten)} ritten gevonden")

for rit in ritten: print(repr(Route(rit)))