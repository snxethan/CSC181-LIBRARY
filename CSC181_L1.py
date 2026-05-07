# We've spent the 1st module working with the fundamentals of Python. It's time to put it all together and build something with some substance to show off what you can do.

# Build a console-based game where players can create monsters and make them battle each other. You will use OOP to model monsters, lists to manage a roster, and logic to simulate simple battles.

# Create a Monster Class
class Monster:
# Attributes:

# name (string)
# type (string — e.g., "Fire", "Water", "Earth")
# health (int)
# attack_power (int)
    def __init__(self, name, type, health, attack_power):
        self.name = name
        self.type = type
        self.health = health
        self.attack_power = attack_power

# Methods:

# attack(other_monster)— reduces the other monster’s health
    def attack(self, other_monster):
        type_advantages = {
            "Fire": "Earth",
            "Earth": "Water",
            "Water": "Fire"
        }

        multiplier = 1.0
        if type_advantages[self.type] == other_monster.type:
            multiplier = 1.5
            effectiveness = "It's super effective!"
        elif type_advantages[other_monster.type] == self.type:
            multiplier = 0.75
            effectiveness = "It's not very effective."
        else:
            effectiveness = ""

        damage = max(1, int(self.attack_power * multiplier))
        other_monster.health -= damage

        if other_monster.health < 0:
            other_monster.health = 0

        print(f"{self.name} attacks {other_monster.name} for {damage} damage!")
        if effectiveness:
            print(effectiveness)
        print(f"{other_monster.name} now has {other_monster.health} health.")

# is_alive() — returns True if health > 0
    def is_alive(self):
        return self.health > 0

# Maintain a Roster (List) of Monsters
monsters = []

# Allow users to:

# Create new monsters
class user_interface:
    def create_monster(self):
        name = input("Enter monster name: ")
        if(not name):
            print("Monster name cannot be empty.")
            return
        type = input("Enter monster type (Fire, Water, Earth): ")
        if(not type):
            print("Monster type cannot be empty.")
            return
        elif(type not in ["Fire", "Water", "Earth"]):
            print("Invalid monster type. Please choose from Fire, Water, or Earth.")
            return
        try:
            health = int(input("Enter monster health: "))
        except ValueError:
            print("Health must be an integer.")
            return
        if(health <= 0):
            print("Health must be a positive integer.")
            return
        try:
            attack_power = int(input("Enter monster attack power: "))
        except ValueError:
            print("Attack power must be an integer.")
            return
        if(attack_power <= 0):
            print("Attack power must be a positive integer.")
            return


        new_monster = Monster(name, type, health, attack_power)
        monsters.append(new_monster)
        print(f"{name} the {type} monster has been created!")
# View existing ones
    def view_monsters(self):
        if not monsters:
            print("No monsters in the roster.")
        else:
            for monster_number, monster in enumerate(monsters):
                print(f"{monster_number + 1}. {monster.name} (Type: {monster.type}, Health: {monster.health}, Attack Power: {monster.attack_power})")

# Make two monsters battle
    def battle_monsters(self):
        # Battle Logic
        if len(monsters) < 2:
            print("Not enough monsters to battle. Please create more monsters.")
            return
        # Player chooses two monsters to battle
        self.view_monsters()
        try:
            choice1 = int(input("Choose the first monster by number: ")) - 1
        except ValueError:
            print("Invalid input. Please enter a valid monster number.")
            return
        if choice1 < 0 or choice1 >= len(monsters):
            print("First monster choice is out of range.")
            return
        try:
            choice2 = int(input("Choose the second monster by number: ")) - 1
        except ValueError:
            print("Invalid input. Please enter a valid monster number.")
            return
        if choice2 < 0 or choice2 >= len(monsters):
            print("Second monster choice is out of range.")
            return
        # if choice1 == choice2:
        #     print("You cannot battle the same monster. Please choose different monsters.")
        #     return
        monster1 = monsters[choice1]
        monster2 = monsters[choice2]
        print(f"\nBattle starts: {monster1.name} vs {monster2.name}!")
        print(f"{monster1.name}: {monster1.health} HP | {monster2.name}: {monster2.health} HP\n")
# Display a simple Console Menu
        # They take turns attacking each other until one faints
        while monster1.is_alive() and monster2.is_alive():
            monster1.attack(monster2)
            if not monster2.is_alive():
                print(f"{monster2.name} has fainted! {monster1.name} wins!")
                break
            monster2.attack(monster1)
            if not monster1.is_alive():
                print(f"{monster1.name} has fainted! {monster2.name} wins!")
                break
            # Display each move and result

# Display a simple Console Menu
    def main_menu():
        ui = user_interface()
        while True:

            print("\nMenu:")
            print("1. Create a monster")
            print("2. View all monsters")
            print("3. Battle monsters")
            print("4. Exit")
            choice = input("Enter your choice: ")
            if choice == '1':
                ui.create_monster()
            elif choice == '2':
                ui.view_monsters()
            elif choice == '3':
                ui.battle_monsters()
            elif choice == '4':
                print("Exiting the game. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


user_interface.main_menu()
