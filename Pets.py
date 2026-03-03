def describe_pet(pet_name, animal_type="dog"):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type} is named {pet_name.title()}.")

#describe_pet("cat", "Jeff")
#describe_pet("cat", "willow")
describe_pet(animal_type="cat",pet_name="alaska")
describe_pet(pet_name="bear", animal_type="dog")
describe_pet("bear")
describe_pet(pet_name="bear")