
import random



chests_opened = 0
token_found = False


items = [
    {"name": "Wood", "rarity": "Common", "chance": 40},
    {"name": "Ammo", "rarity": "Common", "chance": 25},
    {"name": "Rare Weapon", "rarity": "Rare", "chance": 15},
    {"name": "Epic Weapon", "rarity": "Epic", "chance": 10},
    {"name": "Legendary Weapon", "rarity": "Legendary", "chance": 7},
    {"name": "Mythic Weapon", "rarity": "Mythic", "chance": 3}
]

def open_chest():
    global chests_opened, token_found

    chests_opened += 1

    
    if random.randint(1, 137500) == 1:
        token_found = True
        print("🏴‍☠️ PIRATE TOKEN FOUND! 🏴‍☠️")
        print("Chests opened:", chests_opened)
        return

    
    roll = random.randint(1, 100)
    total = 0

    for item in items:
        total += item["chance"]

        if roll <= total:
            print(
                "Chest", chests_opened,
                "| Item:", item["name"],
                "| Rarity:", item["rarity"]
            )
            break


print("🏴‍☠️ FORTNITE PIRATE TOKEN HUNT 🏴‍☠️")
print("Opening chests...")

while not token_found:
    open_chest()

print("\nTotal chests opened:", chests_opened)
print("You finally found the Pirate Token!")

