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
    stations = line.findall(".//siri:RecordedCall", nsp)
    stations.extend(line.findall(".//siri:EstimatedCall", nsp))
    if len(stations) < 1: # voor als er geen stations gevonden worden (gebeurt soms)
        raise IndexError(f"Geen stations: {stations}")
    else:
        startStation:str = stations[0].find(f"siri:StopPointName", nsp).text
        eindStation:str = stations[-1].find(f"siri:StopPointName", nsp).text
        id:int = int(line.find("siri:LineRef", nsp).text[24:-1])
        return (startStation, eindStation, id)

#------------------------------------------------------------------------------------------------------------------------------------

# data van één station
class Station:
    def __init__(self, stationXML, nsp:dict=namespaces):
        self.__name:str = stationXML.find("siri:StopPointName", nsp).text
        self.__code:str = stationXML.find("siri:StopPointRef", nsp).text
        self.__id:str = self.__code.split("nmbssncb_")[-1] # van de vorm '{station}_{perron}:', geen perron bij grensovergangen enzo

    def __str__(self): return f"{self.__name:26}: station {self.getStationID()}{', perron' if self.getPlatformID()!='' else ''} {self.getPlatformID()}"
    def __repr__(self): return f"Station: {self.__name}, {self.__code}"

    def __eq__(self, other):
        if isinstance(other, Station): return repr(self) == repr(other)
        if isinstance(other, str): return other in [self.__name, self.__code, self.__id]
        raise TypeError(f"Can't compare {type(other)} to <Station> type")

    def getName(self): return self.__name
    def getID(self): return self.__id

    def getStationID(self):
        if "_" in self.__id: return int(self.__id[:-1].split("_")[0])
        return int(self.__id[:-1]) # als er geen perron is
    
    def getPlatformID(self):
        if "_" in self.__id: return self.__id[:-1].split("_")[-1]
        return "" # als er geen perron is

#------------------------------------------------------------------------------------------------------------------------------------

# class om handig alles te zoeken over stationslijsten (pivot table van het programma eigenlijk)
class StationDict:
    def __init__(self):
        self.__stations:list[Station] = []
        self.__names = dict()
        self.__ids = dict()

    def __str__(self):
        out = "StationDict:\n"
        for s in self.__stations:
            out += str(s) + "\n"
        return out

    def keys(self): return set(self.__names.keys()).union(self.__ids.keys())

    def getID(self, key):
        if key in self.__names: return self.__names[key]
        if key in self.__ids: return self.__ids[key]
        return -1

    def __contains__(self, item:Station|str|int): return item in self.__stations

    def __getitem__(self, key):
        i = self.getID(key)
        if i==-1: return None
        return self.__stations[i]

    def add(self, value:Station):
        if value in self: return None # sketchy: als het station al in de lijst zit gebeurt er niets? Gebaseerd op __eq__-functie?
        self.__names[value.getName()] = len(self.__stations)
        self.__ids[value.getID()] = len(self.__stations)
        self.__stations.append(value)
        return None

    def __setitem__(self, key:str|int, value:Station):
        i = self.getID(key)
        if i != -1: self.__stations[i] = value
        else: self.add(value)
        return None

    def sorted(self):
        for k in sorted(self.__ids): print(self[k])

    def sortByName(self):
        for k in sorted(self.__names): print(self[k])

#------------------------------------------------------------------------------------------------------------------------------------

class Route:
    def __init__(self, routeXML, stations=0, nsp:dict=namespaces):
        data:list = routeXML.findall(".//siri:RecordedCall", nsp)
        data.extend(routeXML.findall(".//siri:EstimatedCall", nsp))
        self.__stations = []
        if isinstance(stations, StationDict): self.__map = stations # kan allemaal naar dezelfde instance wijzen
        else: self.__map = StationDict()
        self.__synopsis = ("", "", 0)
        try:
            self.__synopsis = lineOverview(routeXML, nsp)
        except IndexError as e:
            print(e)
            print("--"*50)
        for d in data:
            self.__stations.append(Station(d, nsp))
            self.__map.add(Station(d, nsp))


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

#------------------------------------------------------------------------------------------------------------------------------------

def getRoutes(url:str=url_timetable, nsp:str=namespaces):
    data = getUrl(url)
    ritten = getXML(data).findall(".//siri:EstimatedVehicleJourney", nsp)
    stations = StationDict()
    routes = []
    for rit in ritten: routes.append(Route(rit, stations, nsp))
    print(stations.sortByName())
    return routes

def printRoutes(ritten:list[Route]):
    for rit in ritten: print(repr(rit))
    print(len(ritten), "routes found")

def main():
    r = getRoutes()
    printRoutes(r)

if __name__=="__main__": main()