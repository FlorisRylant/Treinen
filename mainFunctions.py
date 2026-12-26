import requests
import json
import xml.etree.ElementTree as ET

# tekst van een API ophalen
def getUrl(url:str) -> str:
    antwoord = requests.get(url)
    print(f"Antwoordstatus: {antwoord.status_code}")
    return antwoord.content

# xml datastructuur krijgen (hier kunnen nog errorchecks in)
def getXML(data:str):
    return ET.fromstring(data)

# dictionaries op een mooiere manier printen
def printDict(d:dict|str, indent:int=0):
    for k in d:
        print(" "*indent, k)
        if isinstance(d[k], dict):
            printDict(d[k], indent+4)
        else:
            print(" "*indent + "    " + str(d[k]))