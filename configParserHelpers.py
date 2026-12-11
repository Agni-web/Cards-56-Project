# CONDITIONS FUNCTIONS: (Handles conversion and verification of the values within constraints)
def buildReturningDict():
    returningDict = {
        "validity": None,
        "error": [],
        "object": None
    }
    return returningDict

def _team1Name(name):
    returningDict = buildReturningDict()
    returningDict["validity"] = name.strip()[:1].isalpha()
    if returningDict["validity"]:
        returningDict["object"] = name
    else:
        returningDict["error"].append(f"Team names are in the wrong format (It can't start with a non-alphabet). Problem: {name}")
    return returningDict

_team2Name = _team1Name

def _suits(x):
    returningDict = buildReturningDict()
    returningDict = buildReturningDict()
    li = [name.strip() for name in s.split(',')]
    length = len(li)
    if length == 4:
        for suit in li:
            # Handles empty strings as well as "" is falsy for isalpha()
            if len(suit) < 2:
                returningDict["validity"] = False
                returningDict["error"].append(f"Suit names are in the wrong format, length of suit name should be more than 1. Problem: {suit}")
                return returningDict
            
        returningDict["validity"] = True
        returningDict["object"] = li  
        return returningDict
    else:
        returningDict["validity"] = False
        returningDict["error"].append(f"There can only be four suits. Problem: {length}")
        return returningDict
    
def _nameOfPlayers(s):
    returningDict = buildReturningDict()
    li = [name.strip() for name in s.split(',')]
    length = len(li)
    if length % 2 == 0 and length > 3:
        for name in li:
            # Handles empty strings as well as "" is falsy for isalpha()
            if name[:1].isalpha() is False:
                returningDict["validity"] = False
                returningDict["error"].append(f"Names of players are in the wrong format (More than 1 character and first character should be an alphabet). Problem: {name}")
                return returningDict
            
        returningDict["validity"] = True
        returningDict["object"] = li  
        return returningDict
    else:
        returningDict["validity"] = False
        returningDict["error"].append(f"Length of player names is wrong (Make it comma seperated values - CSV). Problem: {length}")
        return returningDict

def _noOfCardsAtATime(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if 3 <= number <= 4:
            returningDict["validity"] = True
            returningDict["object"] = number
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The number of cards dealt at a time can only be 3 or 4")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict

def _maxPoints(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if number % 28 == 0:
            returningDict["validity"] = True
            returningDict["object"] = number
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The number of max points must be divisible by 28")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict
    
def _honoursMinCall(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        returningDict["validity"] = True
        returningDict["object"] = number
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict
    
def _noOfPlayers(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if number % 2 == 0:
            returningDict["validity"] = True
            returningDict["object"] = number
        else:
            returningDict["validity"] = False
            returningDict["error"].append("It should be an even no. of players > 3")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict

def _currentBidStarter(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if 1 <= number <= 2:
            returningDict["validity"] = True
            returningDict["object"] = number - 1
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The starting team can either be team 1 or 2")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict

def _boxTeam(number):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if 1 <= number <= 2:
            returningDict["validity"] = True
            returningDict["object"] = number - 1
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The box holding team can either be team 1 or 2")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict

# MODIFIED BY configParser.py at runtime 
def _punishingCardsTotal(number, defaults):
    returningDict = buildReturningDict()
    try:
        number = int(number)
        if 0 < number:
            returningDict["validity"] = True
            returningDict["object"] = defaults["noOfPlayers"]["value"] + number
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The no. of punishing cards to add to no.of players must be greater than 0")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict

def errorFnCreators(linesToRemoveList):
    def encounteredAlready():
        return
    
    return
