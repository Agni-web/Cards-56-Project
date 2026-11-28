"""
Planning to make a temporary file to which I write to, then replace that with the main file at the end in one swap.
A config file is short as is, so this isn't that costly. 
Additionally this secures the program during crashes as the original config file doesn't loose anything, its either every change or none.
I could use the module present in python itself, but I am also making this manually for a learning about files more.
I will use a custom comment starter ":)".
Performance here isn't a factor here as configs are short, so try excepts are used to catch errors in this area.
"""
import os            

# If rule take in the file value and modify it with rule's function, or else use the value received from file
defaults = {
    # Won't be implemented now, but for the future
    "team1Name":                    {"type": str, "default": "Orange",                                                "condition": lambda name: name.strip()[:1].isalpha()},
    "team2Name":                    {"type": str, "default": "Green",                                                 "condition": lambda name: name.strip()[:1].isalpha()},
    "suits": ["Spade", "Clubs", "Heart", "Diamonde"],
    # Also used for calculating no. of players
    "nameOfPlayers": (_nameOfPlayers := 
                                    {"type": str, "default": ["Alice", "Bob", "Charlie", "David", "Advait", "Akash"], "condition": lambda x: len(x) % 2 == 0 and len(x) > 2}),
    "noOfCardsAtATime":             {"type": int, "default": 3,                                                       "condition": lambda x: 3 <= x <= 4},
    "maxPoints":                    {"type": int, "default": (_maxPoints := 56),                                      "condition": lambda x: x % 28 == 0},
    # 12/56 is ratio to loose, you can pick any.., or even a different way to calculate all this.
    "honoursMinCall":               {"type": int, "default": _maxPoints - round((12 / 56) * _maxPoints - 1),          "condition": lambda x: True},
    "noOfPlayers":                  {"type": int, "default": (_noOfPlayers := len(_nameOfPlayers["default"])),        "condition": lambda x: True},
    "currentBidStarter":            {"type": int, "default": 2, "condition": lambda x: 0 <= x <= (_noOfPlayers - 1)},
    # Team who owns the box contained with punishing cards or points.
    "boxTeam":                      {"type": int, "default": 0,                                                       "condition": lambda x: 1 <= x <= 2, "rule": lambda x: x - 1}, # Cuz in code, team 1 is team 0
    # This means, team 0 owns all the punishing cards, and 0 is given to the opposite team (team 1)
    # Allow the player to choose how much to add to the noOfPlayers for the total punishingCards
    "punishingCardsTotal":          {"type": int, "default": _noOfPlayers + 1,                                        "condition": lambda x: 0 < x, "rule": lambda x: defaults["noOfPlayers"]["value"] + x}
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
    "indexOfKeyValuePairs": 0,
    "encounteredUnrecognisedPairsDict": {},
    "encounteredUnrecognisedPairsBool": False
}

defaultsCopy = {}
class configError(Exception):
    pass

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
            for n, line in enumerate(configFile):
                formatting(n, line)

    print(f"All content--- \n{parserDetails["allContent"]}\n")
    print(f"Needed content--- \n{parserDetails["neededContent"]}\n")
    print(f"Unrecognized pairs--- \n{parserDetails["encounteredUnrecognisedPairsDict"]}\n")
    print(f"Errors--- \n{parserDetails["errors"]}\n")
def converter(type_, item):
    try:
        type_(item)
    except(ValueError):
        parserDetails["errors"].append(f"Invalid type for {item}. Expected: {type(type_)}")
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

    if key != defaultsKeys[parserDetails["indexOfKeyValuePairs"]]:
        parserDetails["encounteredUnrecognisedPairsBool"] = True
        parserDetails["encounteredUnrecognisedPairsDict"][key] = value
    else:
        parserDetails["neededContent"].append((key, value))
        converter(defaults[key]["type"], value)

    parserDetails["indexOfKeyValuePairs"] += 1

main()

