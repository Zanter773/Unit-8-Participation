def tshirt_creator(size="l", shirttext="I love Python!"):
    '''Describes what t-shirt was made.'''
    print(f"Your shirt is {size.upper()} in size, and has {shirttext} written on it.")

tshirt_creator()
tshirt_creator("m")

tshirt_creator(size="s", shirttext="Programming is fun!")