"""
Planning to make a temporary file to which I write to, then replace that with the main file at the end in one swap.
A config file is short as is, so this isn't that costly. 
Additionally this secures the program during crashes as the original config file doesn't loose anything, its either every change or none.
I could use the module present in python itself, but I am also making this manually for a learning about files more.
I will use a custom comment starter ":)".
Performance here isn't a factor here as configs are short, so try excepts are used to catch errors in this area.
"""
import os, configParserHelpers

# If rule take in the file value and modify it with rule's function, or else use the value received from file
# Later each entry gets a "value" key as well in converting()
defaults = {
    # Won't be implemented now, but for the future
    "team1Name":                    {"default": "Orange",                                                              "condition": {}},
    "team2Name":                    {"default": "Green",                                                               "condition": {}},
    "suits":                        {"defaults": ["Spade", "Clubs", "Heart", "Diamonde"],                              "condition": {}},
    # Also used for calculating no. of players
    "nameOfPlayers": (_nameOfPlayers := 
                                    {"default": ["Alice", "Bob", "Charlie", "David", "Advait", "Akash"],               "condition": {}}),
    "noOfCardsAtATime":             {"default": 3,                                                                     "condition": {}},
    "maxPoints":                    {"default": (_maxPoints := 56),                                                    "condition": {}},
    # 12/56 is ratio to loose, you can pick any.., or even a different way to calculate all this.
    "honoursMinCall":               {"default": _maxPoints - round((12 / 56) * _maxPoints - 1),                        "condition": {}},
    "noOfPlayers":                  {"default": (_noOfPlayers := len(_nameOfPlayers["default"])),                      "condition": {}},
    "currentBidStarter":            {"default": 2,                                                                     "condition": {}},
    # Team who owns the box contained with punishing cards or points.
    "boxTeam":                      {"default": 0,                                                                     "condition": {}},
    # This means, team 0 owns all the punishing cards, and 0 is given to the opposite team (team 1)
    # Allow the player to choose how much to add to the noOfPlayers for the total punishingCards
    "punishingCardsTotal":          {"default": _noOfPlayers + 1,                                                      "condition": {}}
}

del _nameOfPlayers, _maxPoints, _noOfPlayers
defaultsKeys = list(defaults.keys())
defaultsLength = len(defaults)

nameOfFile = "config"
nameOfFileTemp = nameOfFile + "Temp" + ".txt"
nameOfFile = nameOfFile + ".txt"
parserDetails = {
    "allContent": [],
    "modifiedAllContent": [],
    "errorsFixable": {},
    # Key value pairs gets filtered into encounteredUnrecognized and recognizedKeyValuePairs
    # encounteredUnrecognized gets further filtered to recognizedKeyValuePairs and junk leftover in encountered
    "encounteredNoOfKeyValuePairs": 0,
    "encounteredUnrecognisedPairsDict": {},
    "encounteredUnrecognisedPairsBool": False
}

defaultsCopy = {}

class configError(Exception):
    pass

def assignConditionsToDefaults():
    from functools import partial
    configParserHelpers._punishingCardsTotal = partial(configParserHelpers._punishingCardsTotal, defaults=defaults)
    # Assign functions/conditions to the defaults
    for key in defaults:
        defaults[key]["condition"] = getattr(configParserHelpers, f"_{key}")

def addToDictOfLists(di, key, value):
    if key not in di:
        di[key] = []
    di[key].append(value)
    return # Returns nothing as dicts get modified in place anyway

def getChoice(s, _range, _type):
    while True:
        try:
            choice = _type(input(s))
            if _range[0] <= choice <= _range[1]:
                break
            print(f"The range of integer to select is from {_range[0]} to {_range[1]} (inclusive)")
        except (ValueError):
            print(f"Value must be of type {_type}")
    return choice

def handleSecondChoice(linesToRemoveList, validityDict, choicesDict, li, i, *, argsForGetChoice):
    # Makes one wasteful check in the beginning
    if choicesDict["mainChoice"] == 1:
        pass
    elif choicesDict["mainChoice"] == 2:
        choicesDict["secondChoice"] = getChoice(*argsForGetChoice)
        if choicesDict["secondChoice"] == 1:
            linesToRemoveList.append(int(li[i - 1][0]) - 1) # Converting back from index 1 numbers to 0 indexed numbers
    elif choicesDict["mainChoice"] == 3:
        if validityDict["mainChoice3Validity"] == False:
            validityDict["mainChoice3Validity"] = True
        else:
            linesToRemoveList.append(int(li[i - 1][0]) - 1)
        print("Every entry after the previous entry is removed.")
    elif choicesDict["mainChoice"] == 4:
        linesToRemoveList.append(int(li[i - 1][0]) - 1)
        print("Every entry including the previous entry is removed")

def handleErrors():
    print(f"All content--- \n{parserDetails["allContent"]}\n")
    print(f"Needed content--- ")

    for config in defaults:
        if "value" in defaults[config]:
            print(f"{config} - {defaults[config]["value"]}")
        else:
            addToDictOfLists(parserDetails["errorsFixable"], "valueNotReceived", (config,))
    print()
    # len(parserDetails["errorsFixable"][errorsKey]) - 1
    baseText = {
        "mainChoices": "There are about {} more errors like this, what would you like to do with them?\n",
        "secondChoices": "What would you like to do with the previous entry?\n"
    }

    getChoiceArgs = {
        "errorsFixable": {
            "mainChoices": {
                "encounteredAlready": baseText["mainChoices"] + "1 - Remove every wrong entry (Recommended),\n2 - For deciding the fate of each one yourself,\n3 - Ignore all (Not recommended)",
                "nonKeyValuePair": baseText["mainChoices"] + "1 - Remove every wrong entry (Recommended),\n2 - For deciding the fate of each one yourself,\n3 - Ignore all (Not recommended)",
                "orderOfKey": baseText["mainChoices"] + "1 - Fix the order of keys (Recommended),\n2 - Leave them as is (Not recommended)",
                "unrecognizedKey": baseText["mainChoices"] + "1 - Remove all (Recommended),\n2 - Leave them as is (Not recommended)",
                "valueError": baseText["mainChoices"] + "1 - Provide values manually (Needed),\n2 - Ignore all (Program will exit afterwards)",
                "valueNotReceived": baseText["mainChoices"] + "1 - Provide the value yourself for each (Needed),\n2 - Ignore all (Program will exit afterwards)"
            },
            "secondChoices": {
                "valueNotReceived": (baseText["secondChoices"] + "1 - To provide values yourself, 2 - Skip and fix the other errors and close out.\n", (1, 2), int),
                "encounteredAlready": (baseText["secondChoices"] + "1 - To remove, 2 - Keep\n", (1, 2), int),
                "nonKeyValuePair": (baseText["secondChoices"] + "1 - To remove, 2 - Keep\n", (1, 2), int),
                "orderOfKey": (baseText["secondChoices"] + "1 - To fix (Recommended), 2 - Keep (Not recommended)\n", (1, 2), int)
            },
        }
    }

    if parserDetails["errorsFixable"]:
        print("Errors--- ")

        keysOfErrorsFixable = list(getChoiceArgs["errorsFixable"].keys())
        for errorsKey in parserDetails["errorsFixable"]:
            linesToRemoveList = []
            validityDict = {"mainChoice": True, "mainChoice3Validity": False}
            choicesDict = {"mainChoice": None,
                           "secondChoice": None
                           }
            # I need to deal with diff errors differently, like orderOfKeys need different choices than whats presented,
            # both in mainChoices and secondChoices

            # !!! The code assumes every error possible in errorsFixable is already added in getChoiceArgs or it can fail silently.
            # Im using error for readability, in the main string filled areas, whereas i for only when needed to access the same using subtraction.
            for i, error in enumerate(parserDetails["errorsFixable"][errorsKey]):
                handleSecondChoice(linesToRemoveList, validityDict, choicesDict, parserDetails["errorsFixable"][errorsKey], 
                                   i, argsForGetChoice=getChoiceArgs["errorsFixable"][errorsKey])

                if errorsKey == keysOfErrorsFixable[0]:
                    print(f"Value not received for the config - {error[0]}")
                elif errorsKey == keysOfErrorsFixable[1]:
                    print(f"At line {error[0]} - Found a key - {error[1]} that was already encountered before. By default the first instance ({error[2]}) is taken into account, but for avoiding confusion remove the duplicate key-value pairs.")
                elif errorsKey == keysOfErrorsFixable[2]:
                    # Line comes with its own \n, so I get one extra \n than needed
                    print(f"Found a non key-value pair config at line {error[0]}. Problem: {error[1]}", end="")
                elif errorsKey == keysOfErrorsFixable[3]:
                    print(f"Order of key - {error[0]} was wrong")

                if validityDict["mainChoice"]:
                    choicesDict["mainChoice"] = getChoice(f"There are about {len(parserDetails["errorsFixable"][errorsKey]) - 1} more errors like this, what would you like to do with them?\n1 - Ignore all (not recommended),\n2 - For deciding the fate of each one yourself,\n3 - Remove every entry afterwards the first,\n4 - Remove every wrong entry including the one before\n", (1, 4), int)
                    validityDict["mainChoice"] = False

            # For dealing with the last one which is beyond the for loop range
            handleSecondChoice(linesToRemoveList, validityDict, choicesDict, parserDetails["errorsFixable"][errorsKey], 
                               i + 1, argsForGetChoice=getChoiceArgs["errorsFixable"][errorsKey])

            print(linesToRemoveList)
def main():
    if os.path.exists(nameOfFile) is False:
        with open(nameOfFile, "xt"):
            pass
        # DO this later
    if os.path.exists(nameOfFileTemp) is False:
        with open(nameOfFileTemp, "xt"):
            pass
    with open(nameOfFile, "rt") as configFile:
        with open(nameOfFileTemp) as configFileTemp:
            assignConditionsToDefaults()
            for n, line in enumerate(configFile):
                formatting(n, line)

            handleEncounteredUnrecognisedPairsDict()
            handleErrors()

            return

""" If the matching key in file is corresponding to index in default of the same key, then due to the order of the code, it may get registered first, and rest gets the repeated
 key error, while if they are in random order, it may not show the error in the same order, this is intentional.
 At the end of the day, every entry gets checked to see if a valid one exists, then if one does exist, rest gets hit with the 
 registered already error """
def valueCheckerAndAppender(config, key, value, n, *, mode = None):
    # value key only exists if we found a successful match for the key
    if "value" in config:
        if not mode == "Direct":
            addToDictOfLists(parserDetails["errorsFixable"], "encounteredAlready", (n + 1 , key, config["value"]))
        else:
            print("!!! Function call should not have been made")
    else:
        returningDict = config["condition"](value)

        if returningDict["validity"]:
            config["value"] = returningDict["object"]
            return True
        else:
            if returningDict["error"]:
                for err in returningDict["error"]:
                    if not mode == "Direct":
                        addToDictOfLists(parserDetails["errorsFixable"], "valueError", (n + 1, err))
                    else:
                        print(err)
            return False

def formatting(n, line):
    parserDetails["allContent"].append(line)

    if line.startswith((":)", " ", "\n")):
        return

    temp = [result.strip() for result in line.split(':', 1)]
    if (len(temp) < 2):
        addToDictOfLists(parserDetails["errorsFixable"], "nonKeyValuePair", (n + 1, line))
        return
    key, value = temp

    # Let it complete making a dict, then use O(1) checks in an O(n) loop through the defaults dict to see if there is any corresponding keys
    # if not, raise an error. # The reverse would be O(n^2)
    if key != defaultsKeys[parserDetails["encounteredNoOfKeyValuePairs"]]:
        parserDetails["encounteredUnrecognisedPairsBool"] = True

        # Goal is to protect against duplicate entries, if it is however arriving in order, then it obviously can't have
        # duplicate entries, which is why there is no safety mechanism needed when key matches defaultsKeys[encounteredNoOfKeyValuePairs]
        addToDictOfLists(parserDetails["encounteredUnrecognisedPairsDict"], key, (value, n))
    else:
        valueCheckerAndAppender(defaults[key], key, value, n)

    # Protects against list index out of range when you encounter more keys than whats there in defaults in formatting()
    if (parserDetails["encounteredNoOfKeyValuePairs"] < defaultsLength - 1):
        parserDetails["encounteredNoOfKeyValuePairs"] += 1

def handleEncounteredUnrecognisedPairsDict():
    popInvalidOrder = []
    popInvalidKeys = []
    for key in parserDetails["encounteredUnrecognisedPairsDict"]:
        if (key in defaultsKeys):
            # Hard coded to take the first value here, [0] but if that isn't there, try subsequent ones to see if one is valid.
            for value, lineNo in parserDetails["encounteredUnrecognisedPairsDict"][key]:
                valueCheckerAndAppender(defaults[key], key, value, lineNo)
                popInvalidOrder.append((lineNo, key))
        else:
            # Handles things like dawn: adoka (Unrecognized pairs with no valid key)
            for value, lineNo in parserDetails["encounteredUnrecognisedPairsDict"][key]:
                popInvalidKeys.append((lineNo, key))

    oldKey = None
    for lineNo, key in popInvalidOrder:
        # Handles things like maxPoints in line 1 (Valid key but not in correct order)
        addToDictOfLists(parserDetails["errorsFixable"], "orderOfKey", (lineNo, key))
        if oldKey != key:
            parserDetails["encounteredUnrecognisedPairsDict"].pop(key)
        oldKey = key

    oldKey = None
    for lineNo, key in popInvalidKeys:
        # Handles things like dawn: adoka (Unrecognized pairs with no valid key)
        addToDictOfLists(parserDetails["errorsFixable"], "unrecognizedKey", (lineNo, key))
        if oldKey != key:
            parserDetails["encounteredUnrecognisedPairsDict"].pop(key)
        oldKey = key

    return
main()

# Personal notes ----

# --Low priority
""""""

