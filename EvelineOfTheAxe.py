import os
import time
import random

# Set sleep time
SLEEP_TIME = 3.5

clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')

# --- Player state ---
player = {
    "origin": "tavern",
    "health": 100,
    "strength": 5,
    "intelligence": 4,
    "luck": 0,
    "inventory": []
}

MAX_INTELLIGENCE = 5

# --- Intro ---
def intro():
    clear()
    print("You awake after a night in the tavern. You leave your room at the inn.")
    time.sleep(SLEEP_TIME)
    print("Outside, the town bustles as you reach the village edge.")
    time.sleep(SLEEP_TIME)
    print("You think, 'This artifact better be worth it.'")
    time.sleep(SLEEP_TIME)
    print("Maybe it's worth getting more information before you move forward?")
    time.sleep(SLEEP_TIME)
    clear()

# --- First fork: town (INT) vs forest (STR) ---
def forest_town_scene(player):
    clear()
    print("You stand before the clearing in the forest.")
    print("1) Turn back to town and learn more (+1 Intelligence)")
    print("2) Move forward into the forest (+1 Strength)")
    while True:
        choice = input("> ").strip().lower()
        if choice in ("1", "turn back", "back", "town"):
            player["intelligence"] += 1
            clear()
            print("You consult the town scholar and decode notes about the ruins. Intelligence +1.")
            time.sleep(SLEEP_TIME)
            return forest_entry_scene(player, approach="intelligence")
        if choice in ("2", "move forward", "forward", "forest"):
            player["strength"] += 1
            clear()
            print("You press into the treeline without hesitation. Strength +1.")
            time.sleep(SLEEP_TIME)
            return forest_entry_scene(player, approach="strength")
        print("Invalid input. Type 1 or 2.")

def forest_entry_scene(player, approach):
    clear()
    if approach == "intelligence":
        print("Armed with new clues, you enter the forest.")
    else:
        print("Muscles tense, you enter the forest.")
    time.sleep(SLEEP_TIME)
    print("The canopy closes overhead. Strange noises rustle in a nearby bush...")
    time.sleep(SLEEP_TIME)
    return investigate_noises_scene(player)

#  Investigate vs ignore 
def investigate_noises_scene(player):
    print("Do you want to investigate or ignore?")
    print("1) Investigate the noises (+1 Luck)")
    print("2) Ignore them and move on")
    while True:
        choice = input("> ").strip().lower()
        if choice in ("1", "investigate", "check", "look"):
            player["luck"] += 1
            return goblin_encounter(player)
        if choice in ("2", "ignore", "move on", "walk away"):
            return fairy_encounter(player)
        print("Invalid input. Type 1 or 2.")

#  Investigate path: Goblin -> potion -> wheel -> stone chamber merge
def goblin_encounter(player):
    clear()
    print("You part the branches and a goblin pops up, hands raised. \"Peace! Peace!\"")
    time.sleep(SLEEP_TIME)
    print("He offers a small vial. \"Potion for brave ears. Drink, friend.\"")
    time.sleep(SLEEP_TIME)
    POTION_HEAL = 15
    player["health"] += POTION_HEAL
    print(f"\nYou drink the potion. Health +{POTION_HEAL}.")
    time.sleep(SLEEP_TIME)
    print("The goblin grins and gestures deeper into the woods. \"Come, village games!\"")
    time.sleep(SLEEP_TIME)
    return goblin_village_wheel(player)

def goblin_village_wheel(player):
    clear()
    print("You arrive at a bustling goblin village. A painted wheel stands in the square.")
    time.sleep(SLEEP_TIME)
    print("A goblin barker shouts, \"Spin! Win shiny charm!\"")
    input("\nPress Enter to spin the wheel...")
    clear()
    win = random.random() < 0.6
    if win:
        print("The wheel clacks to a stop on a gleaming charm. The crowd erupts!")
        LUCK_BONUS = 5
        player["luck"] += LUCK_BONUS
        print(f"You receive the Goblin Lucky Charm. Luck +{LUCK_BONUS}.")
        time.sleep(SLEEP_TIME)
        print("\nWith your newfound luck, you spot a large opening in the trees ahead...")
        print("A massive stone chamber stands before you, carved with ancient symbols.")
        time.sleep(SLEEP_TIME)
    else:
        print("The wheel slows... and lands on a painted skull. The crowd groans in sympathy.")
        print("A goblin hands you a pouch of dried herbs. \"Consolation prize!\" (No effect.)")
        time.sleep(SLEEP_TIME)
        print("As the crowd disperses, you follow a dimly lit trail through the woods...")
        time.sleep(SLEEP_TIME)
        print("It opens into a clearing with a massive stone structure.")
        time.sleep(SLEEP_TIME)
    return stone_challenge_chamber(player)

# --- Ignore path: Fairy -> stone chamber merge ---
def fairy_encounter(player):
    clear()
    print("You turn away. A soft chime rings; a tiny fairy appears, eyes sparkling.")
    time.sleep(SLEEP_TIME)
    print("\"Curious hearts go far,\" she whispers, tapping your forehead.")
    time.sleep(SLEEP_TIME)
    print("The world folds like paper. You blink and stand in a stone chamber...")
    time.sleep(SLEEP_TIME)
    return stone_challenge_chamber(player)

# --- Shared: stone chamber riddle ---
def stone_challenge_chamber(player):
    clear()
    print("Runes glow along the walls of the stone chamber.")
    time.sleep(SLEEP_TIME)
    print("A voice echoes: \"Prove your wit, and the path forward shall open.\"")
    time.sleep(SLEEP_TIME)
    print("\nRiddle: I speak without a mouth and hear without ears. I have nobody,")
    print("but I come alive with wind. What am I?")
    attempts = 3
    while attempts > 0:
        ans = input("> ").strip().lower()
        if "echo" in ans:
            print("\nThe runes flare, then fade. A stone door grinds open.")
            time.sleep(SLEEP_TIME)
            break
        attempts -= 1
        if attempts:
            print(f"Not quite. {attempts} attempt(s) left.")
        else:
            print("\nThe chamber sighs and releases you anyway. \"Another time,\" the voice says.")
    time.sleep(SLEEP_TIME)
    return yellow_heart_room(player)

def yellow_heart_room(player):
    clear()
    print("Beyond the door, a raised platform dominates a silent hall.")
    time.sleep(SLEEP_TIME)
    print("At its center, a YELLOW HEART pulses with a slow, golden light.")
    time.sleep(SLEEP_TIME)
    input("\nPress Enter to step onto the platform and take the heart...")
    player["inventory"].append("Yellow Heart")
    print("Warmth floods your chest as you grasp the relic.")
    time.sleep(SLEEP_TIME)
    print("The ceiling trembles. Dust falls. Something massive shifts overhead...")
    time.sleep(SLEEP_TIME)
    print("With a thunderous crash, a giant duck-like beast drops from the shadows—")
    print("EVELINE OF THE AXE—its eyes cold, an enormous axe clutched in both claws.")
    time.sleep(SLEEP_TIME)
    return eveline_outcome(player)

# --- Boss outcomes ---
def eveline_outcome(player):
    if player["luck"] >= 6:
        clear()
        print("A loose stone skitters under Eveline's talon.")
        time.sleep(SLEEP_TIME)
        print("She lurches forward, slips—")
        time.sleep(SLEEP_TIME)
        print("—and crashes from the platform into the abyss below.")
        time.sleep(SLEEP_TIME)
        return post_boss_victory(player, method="luck")

    if player["intelligence"] >= MAX_INTELLIGENCE:
        clear()
        print("This ending is not complete.")
        time.sleep(SLEEP_TIME)
        return
    if player["strength"] >= 6:
        clear()
        print("This ending is not complete.")
        time.sleep(SLEEP_TIME)
        return

    clear()
    print("This ending is not complete.")
    time.sleep(SLEEP_TIME)

def post_boss_victory(player, method):
    clear()
    print("Silence returns as dust settles over the abyss.")
    time.sleep(SLEEP_TIME)
    print("A hidden passage opens behind the platform.")
    time.sleep(SLEEP_TIME)
    print("You step forward into the dark beyond...")
    time.sleep(SLEEP_TIME)

# --- Run ---
def run_game():
    intro()
    forest_town_scene(player)

if __name__ == "__main__":
    run_game()
