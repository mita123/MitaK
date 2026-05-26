user_data1= {
    'name' : 'mimmy',
    'age' : '33',
    'height' : '150 '
}
print (f'You are {user_data1['name']},{user_data1['age']} years old, and {user_data1['height']} cm height  ')
user_data2= {
    'name' : 'Swazi',
    'age' : '30',
    'height' : '160.00 ',
}

for user in user_data2:
        print(f'You are {user_data2['name']},{user_data2['age']} years old, and {user_data2['height']}cm height   ')
        break

from MitaK.Lesson3.Function import add
answer = add(150, 160)
#answer = add(user_data1['height'], user_data2['height'])
print (f'Total height of both users is {answer}cm')


