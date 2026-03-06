def get_formatted_name(first_name, last_name, middle_name=""):
        """Return a full name, neatly formatted."""
        if middle_name:
             full_name = f'{first_name} {middle_name} {last_name}'
        else:
            full_name = f'{first_name} {last_name}'
        return full_name.title()

musician = get_formatted_name("jimi", "hendrix")
print(musician)
musician = get_formatted_name("john", "lee", "hooker")
print(musician)

# This is an infinite loop!
while True:
      print('\nPlease tell me your name: ')
      print('(Press q to quit at any time.)')

      f_name = input("First Name: ")
      if f_name == "q":
            break
      l_name = input("Last Name: ")
      if l_name == "q":
            break
      formatted_name = get_formatted_name(f_name,l_name)
      print(f'Welcome, {formatted_name}')

