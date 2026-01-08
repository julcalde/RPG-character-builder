full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return "The character name should be a string"
    if name == "":
        return "The character should have a name"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"
    stats = {"STR": strength, "INT": intelligence, "CHA": charisma}
    for stat in stats.values():
        if not isinstance(stat, int):
            return "All stats should be integers"
    for stat in stats.values():
        if stat < 1:
            return "All stats should be no less than 1"
    for stat in stats.values():
        if stat > 4:
            return "All stats should be no more than 4"
    if sum(stats.values()) != 7:
        return "The character should start with 7 points"
    
    character_string = name
    for key in ['STR', 'INT', 'CHA']:
        stat = stats[key]
        character_string += f'\n{key} {full_dot*stat}{empty_dot*(10-stat)}'

    return character_string


def main():
    print("Character Creator")
    print("You have 7 points to distribute between Strength (STR), Intelligence (INT), and Charisma (CHA).")
    print("Each stat must be an integer between 1 and 4.\n")
    
    while True:
        name = input("Enter character name (max 10 characters, no spaces): ").strip()
        
        result = create_character(name, 1, 1, 1)  # temporary call to check name only
        if isinstance(result, str) and "name" in result.lower():
            print(result)
            continue
        break
    
    while True:
        try:
            strength = int(input("Enter Strength (1-4): "))
            intelligence = int(input("Enter Intelligence (1-4): "))
            charisma = int(input("Enter Charisma (1-4): "))
        except ValueError:
            print("Please enter integer values for stats.\n")
            continue
        
        result = create_character(name, strength, intelligence, charisma)
        
        if isinstance(result, str) and "should" in result.lower():
            print(result + "\n")
        else:
            print("\nYour character:\n")
            print(result)
            break
    
    print("\nCharacter creation complete!")


if __name__ == "__main__":
    main()