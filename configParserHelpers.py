# CONDITIONS FUNCTIONS: (Handles conversion and verification of the values within constraints)
returningDict = {
    "validity": None,
    "error": [],
    "object": None
}
def _team1Name(name):
    returningDict["validity"] = name.strip()[:1].isalpha()
    if returningDict["validity"]:
        returningDict["object"] = name
    else:
        returningDict["error"].append(f"Team names are in the wrong format (It can't start with a non-alphabet). Problem: {name}")
    return returningDict

_team2Name = _team1Name

def _suits(x):
    returningDict["validity"] = True
    if returningDict["validity"]:
        returningDict["object"] = x
    else:
        returningDict["error"].append(f"Work not in Progress. Problem: {x}")
    return returningDict

def _nameOfPlayers(s):
    li = [name.strip() for name in s.split(',')]
    length = len(li)
    if length % 2 == 0 and length > 3:
        for name in li:
            # Handles empty strings as well as "" is falsy for isalpha()
            if name[:1].isalpha() is False:
                returningDict["validity"] = False
                returningDict["error"].append(f"Names of players are in the wrong format (Make it comma seperated values - CSV). Problem: {name}")
                return returningDict
            
        returningDict["validity"] = True
        returningDict["object"] = li  
        return returningDict
    else:
        returningDict["validity"] = False
        returningDict["error"].append(f"Length of player names is wrong. Problem: {length}")
        return returningDict

def _noOfCardsAtATime(number):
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
    try:
        number = int(number)
        if number % 28 == 0:
            returningDict["validity"] = True
            returningDict["object"] = number
        else:
            returningDict["validity"] = False
            returningDict["error"].append("The number of max points must be disible by 28")
        return returningDict
    except:
        returningDict["validity"] = False
        returningDict["error"].append("Couldn't convert the number to an integer")
        return returningDict
    
def _honoursMinCall(number):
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
     
