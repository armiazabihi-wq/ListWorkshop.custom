def getMean(aList):
    antal = len(aList)
    sum = 0

    for item in aList:
        sum = sum + item

    resultat = sum / antal

    return resultat