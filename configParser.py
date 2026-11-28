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

nameOfFile = "config"
nameOfFileTemp = nameOfFile + "Temp" + ".txt"
nameOfFile = nameOfFile + ".txt"
parserDetails = {
    "allContent": [],
    "neededContent": [],
    "errors": [],
    "indexOfKeyValuePairs": {"encountered": 0, "line": []},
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

            print(f"All content--- \n{parserDetails["allContent"]}\n")
            print(f"Needed content--- \n{parserDetails["neededContent"]}\n")
            print(f"Unrecognized pairs--- \n{parserDetails["encounteredUnrecognisedPairsDict"]}\n")

            if parserDetails["errors"]:
                print("Errors--- \n")
                for error in parserDetails["errors"]:
                    print(error)
                print()
                return

def valueCheckerAndAppender(config, key, value):
    returningDict = config["condition"](value)

    if returningDict["validity"]:
        parserDetails["neededContent"].append((key, returningDict["object"]))
    else:
        if returningDict["error"]:
            for err in returningDict["error"]:
                parserDetails["errors"].append(err)

def formatting(n, line):
    parserDetails["allContent"].append(line)

    if line.startswith((":)", " ", "\n")):
        return

    temp = [result.strip() for result in line.split(':', 1)]
    if (len(temp) < 2):
        parserDetails["errors"].append(f"Found a non key-value pair config at line {n + 1}")
        return
    key, value = temp

    # Let it complete making a dict, then use O(1) checks in an O(n) loop through the defaults dict to see if there is any corresponding keys
    # if not, raise an error. # The reverse would be O(n^2)

    if key != defaultsKeys[parserDetails["indexOfKeyValuePairs"]["encountered"]]:
        parserDetails["encounteredUnrecognisedPairsBool"] = True
        parserDetails["encounteredUnrecognisedPairsDict"][key] = value
    else:
        valueCheckerAndAppender(defaults[key], key, value)
    
    parserDetails["indexOfKeyValuePairs"]["encountered"] += 1
    parserDetails["indexOfKeyValuePairs"]["line"].append(line)

main()

# Tested error of first function in configParserHelpers
