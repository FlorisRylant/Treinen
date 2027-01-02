from pathlib import Path
from datetime import date, timedelta, time

def checkData():
    try:
        with open(Path.cwd() / "Data" / "feed_info.txt") as file:
            dag = date(*[int(x) for x in file.read().split(",")[-1].strip("\n").split("-")])
            vandaag = date.today()
            print(f"Last fetched {vandaag - dag} ago")
            file.close()
    except:
        print("Data afwezig")


def main():
    checkData()

if __name__=="__main__": main()