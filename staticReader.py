def checkData():
    try:
        with open("C:/Users/flori/Desktop/Programmeren/NMBS/treinData/Treinen/Data/feed_info.txt") as file:
            print(file.read())
            file.close()
    except:
        print("Data afwezig")

def main():
    checkData()

if __name__=="__main__": main()