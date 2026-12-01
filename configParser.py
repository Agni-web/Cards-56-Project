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
    "errorsUnfixable": [],
    "errorsFixable": [],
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

            handleErrors()

            print(f"All content--- \n{parserDetails["allContent"]}\n")
            print(f"Needed content--- \n", end="")
            for config in defaults:
                if "value" in defaults[config]:
                    print(f"{config} - {defaults[config]["value"]}")
                else:
                    parserDetails["errorsFixable"].append(f"Value not received for the config - {config}")
            print()
            print(f"Unrecognized pairs--- \n{parserDetails["encounteredUnrecognisedPairsDict"]}\n")
            if parserDetails["errorsUnfixable"] or parserDetails["errorsFixable"]:
                print("Errors--- ")
                print("Unfixable---")
                for error in parserDetails["errorsUnfixable"]:
                    print(error)
                print("Fixable---")
                for error in parserDetails["errorsFixable"]:
                    print(error)
                print()
                return

""" If the matching key in file is corresponding to index in default of the same key, then due to the order of the code, it may get registered first, and rest gets the repeated
 key error, while if they are in random order, it may not show the error in the same order, this is intentional.
 At the end of the day, every entry gets checked to see if a valid one exists, then if one does exist, rest gets hit with the 
 registered already error """
def valueCheckerAndAppender(config, key, value, n):
    # value key only exists if we found a successful match for the key
    if "value" in config:
        parserDetails["errorsFixable"].append(f"At line {n + 1} - Found a key - {key} that was already encountered before. By default the first instance ({config["value"]}) is taken into account, but for avoiding confusion remove the duplicate key-value pairs.")
    else:
        returningDict = config["condition"](value)

        if returningDict["validity"]:
            config["value"] = returningDict["object"]
            return True
        else:
            if returningDict["error"]:
                for err in returningDict["error"]:
                    err = f"At line {n + 1} - " + err
                    parserDetails["errorsUnfixable"].append(err)
            return False

def formatting(n, line):
    parserDetails["allContent"].append(line)

    if line.startswith((":)", " ", "\n")):
        return

    temp = [result.strip() for result in line.split(':', 1)]
    if (len(temp) < 2):
        parserDetails["errorsFixable"].append(f"Found a non key-value pair config at line {n + 1}")
        return
    key, value = temp

    # Let it complete making a dict, then use O(1) checks in an O(n) loop through the defaults dict to see if there is any corresponding keys
    # if not, raise an error. # The reverse would be O(n^2)
    if key != defaultsKeys[parserDetails["encounteredNoOfKeyValuePairs"]]:
        parserDetails["encounteredUnrecognisedPairsBool"] = True

        # Goal is to protect against duplicate entries, if it is however arriving in order, then it obviously can't have
        # duplicate entries, which is why there is no safety mechanism needed when key matches defaultsKeys[encounteredNoOfKeyValuePairs]
        if key not in parserDetails["encounteredUnrecognisedPairsDict"]:
            parserDetails["encounteredUnrecognisedPairsDict"][key] = []

        parserDetails["encounteredUnrecognisedPairsDict"][key].append((value, n))
    else:
        valueCheckerAndAppender(defaults[key], key, value, n)

    # Protects against list index out of range when you encounter more keys than whats there in defaults in formatting()
    if (parserDetails["encounteredNoOfKeyValuePairs"] < defaultsLength - 1):
        parserDetails["encounteredNoOfKeyValuePairs"] += 1

def handleErrors():
    popKeys = []
    for key in parserDetails["encounteredUnrecognisedPairsDict"]:
        if (key in defaultsKeys):
            indexOfDefaultKeys = defaultsKeys.index(key)
            # Hard coded to take the first value here, [0] but if that isn't there, try subsequent ones to see if one is valid.
            for value, lineNo in parserDetails["encounteredUnrecognisedPairsDict"][key]:
                valueCheckerAndAppender(defaults[key], key, value, lineNo)
            popKeys.append(key)

    for key in popKeys:
        parserDetails["errorsFixable"].append(f"Order of key - {key} was wrong")
        #parserDetails["encounteredUnrecognisedPairsDict"].pop(key)
    return
main()

# Personal notes ----

# --Low priority
""""""

