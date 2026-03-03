def greet_users(names):
    """Print a simple greeting for each name in a list."""
    for name in names:
        msg = f'Hello, {name.title()}'
        print(msg)

usernames = {'hannah', 'ty', 'margot'}
greet_users(usernames)