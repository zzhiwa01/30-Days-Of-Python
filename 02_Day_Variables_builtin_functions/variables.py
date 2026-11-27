# Variables in Python

first_name = 'Zhiwa'
last_name = 'Habib'
country = 'Russia'
city = 'Belgorod'
age = 26
is_married = False
skills = ['Python', 'Networking', 'C#', 'HTML', 'CSS']
person_info = {
    'firstname': 'Zhiwa',
    'lastname': 'Habib',
    'country': 'Russia',
    'city': 'Belgogrd'
}

# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

# Declaring multiple variables in one line

first_name, last_name, country, age, is_married = 'Zhiwa', 'Habib', 'Russia', 26, False

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)

print(len(first_name))
