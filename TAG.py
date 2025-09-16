import sys

# A simple text adventure engine with 16 sublevels
# Each sublevel is represented as a function.

# --- Utilities ---
def ask_choice(prompt, options):
    """Ask user to choose from options (dict: key->text)."""
    print("\n" + prompt)
    for k, v in options.items():
        print(f"[{k}] {v}")
    choice = input("> ").strip()
    while choice not in options:
        print("Invalid choice. Try again.")
        choice = input("> ").strip()
    return choice

# --- Sublevels ---
def sublevel_1():
    print("You wake up in a dark forest. There's a path ahead.")
    return ask_choice("Where do you go?", {"1": "North", "2": "East"})

def sublevel_2():
    print("You see a river flowing rapidly.")
    return ask_choice("What do you do?", {"1": "Swim across", "2": "Follow the river"})

def sublevel_3():
    print("A small village appears with smoke rising from chimneys.")
    return ask_choice("Do you:", {"1": "Enter village", "2": "Avoid it"})

def sublevel_4():
    print("You find a treasure chest hidden under leaves.")
    return ask_choice("Open it?", {"1": "Yes", "2": "No"})

def sublevel_5():
    print("Inside the chest is a glowing sword.")
    return ask_choice("Take sword?", {"1": "Yes", "2": "Leave it"})

def sublevel_6():
    print("A wolf blocks your path.")
    return ask_choice("Fight or flee?", {"1": "Fight", "2": "Run"})

def sublevel_7():
    print("The wolf is gone, but you hear whispers.")
    return ask_choice("Follow whispers?", {"1": "Yes", "2": "No"})

def sublevel_8():
    print("You find an old library inside a cave.")
    return ask_choice("Read books?", {"1": "Yes", "2": "Leave"})

def sublevel_9():
    print("A wizard appears, offering knowledge.")
    return ask_choice("Accept offer?", {"1": "Yes", "2": "Decline"})

def sublevel_10():
    print("The wizard gives you a riddle.")
    return ask_choice("What is always coming but never arrives?", {"1": "Tomorrow", "2": "Sun", "3": "Future"})

def sublevel_11():
    print("You step into a glowing portal.")
    return ask_choice("Stay or enter?", {"1": "Enter", "2": "Stay"})

def sublevel_12():
    print("You arrive in a fiery land of volcanoes.")
    return ask_choice("Climb volcano?", {"1": "Yes", "2": "No"})

def sublevel_13():
    print("A dragon emerges!")
    return ask_choice("Fight dragon?", {"1": "Yes", "2": "Hide"})

def sublevel_14():
    print("The dragon breathes fire.")
    return ask_choice("Defend with sword?", {"1": "Yes", "2": "No"})

def sublevel_15():
    print("You defeated the dragon and found the jewel!")
    return ask_choice("Take jewel?", {"1": "Yes", "2": "Leave it"})

def sublevel_16():
    print("You return home victorious. Game Over!")
    sys.exit()

# --- Story flow (linear chain of sublevels for demo) ---
sublevels = [
    sublevel_1, sublevel_2, sublevel_3, sublevel_4,
    sublevel_5, sublevel_6, sublevel_7, sublevel_8,
    sublevel_9, sublevel_10, sublevel_11, sublevel_12,
    sublevel_13, sublevel_14, sublevel_15, sublevel_16
]

# --- Game loop ---
def main():
    print("=== Welcome to the Adventure ===")
    for fn in sublevels:
        fn()

if __name__ == "__main__":
    main()
