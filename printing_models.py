def print_models(unprinted_designs, completed_models):
    """
     Simulate printing each design, until none are left
     Move each model to completed_models after printing
    """
    errored_designs = []
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        if current_design == "dodecahedron":
            print("Can't print dodecahedrons out right now. Skipping")
            errored_designs.append(current_design)
        else:
            print(f'Print Model: {current_design}')
            completed_models.append(current_design)
    
    unprinted_designs = errored_designs

def show_completed_models(completed_models):
    """Display all completed models"""
    print("\nThe following models have been printed: ")
    for completed_model in completed_models:
        print(completed_model)

# Start with some designs that need to be printed
unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)


# Added some new orders!
unprinted_designs.append("6 sided Dice")
unprinted_designs.append('pen')

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)

