import random

data = {
    'animal' : [
        'tiger', 'elephant', 'rabbit', 'giraffe', 'penguin', 'dolphin', 'alligator', 'kangaroo', 'zebra', 'cheetah'
    ], 
    'food_or_drinks': [
        'pizza', 'hamburger', 'chocolate', 'spaghetti', 'pancake', 'smoothie', 'sandwich', 'croissant', 'strawberry', 'avocado'
    ], 
    'programming': [
        'python', 'variable', 'function', 'database', 'algorithm', 'javascript', 'compiler', 'framework', 'internet', 'binary'
    ], 
    'countries_or_cities': [
        'brazil', 'canada', 'france', 'japan', 'egypt', 'istanbul', 'sydney', 'madrid', 'moscow', 'nairobi'
    ]
}
categories = data.keys()
selected_category_flag = False
win_flag = False
lose_flag = False
wrong_attempt = 0
user_guesses = []
result = []

print('Welcome to Hangman Game by Python :-)')
print('Please, select one of the categories to play:')
index = 1
for category in categories:
    category = category.replace('_', ' ').title()
    print(f'{index}- {category}')

selected_category = input('Enter the name of category: ')
selected_category = selected_category.replace(' ', '_').lower()
while not selected_category_flag:
    if selected_category in categories:
        random_word = random.choice(data[selected_category])
        len_random_word = len(random_word)
        for i in range(0, len_random_word):
            result.append(0)
        selected_category_flag = True
    else:
        print('You have entered incorrect value!')
        selected_category = input('Please, enter the exact word of category: ')

print(f'\nThe word is {len_random_word} characters.')
for r in random_word:
    print('_ ', end='')

def display_user_guesses():
    for i, r in enumerate(random_word):
        if r in user_guesses:
            result[i] = 1
            print(f'{r} ', end='')
        else:
            print('_ ', end='')

def display_hangman():
    print(f'You have tried {wrong_attempt} times wrongly!')
    match wrong_attempt:
        case 1:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            for i in range(0, 5):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")
        case 2:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}|")
            for i in range(0, 3):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")
        case 3:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}/|")
            print(f"{' ' * 4}||{' ' * 4}|")
            for i in range(0, 3):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")
        case 4:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}/|\\")
            print(f"{' ' * 4}||{' ' * 4}|")
            for i in range(0, 3):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")
        case 5:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}/|\\")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 3}/")
            for i in range(0, 2):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")
        case 6:
            print(f"{' ' * 4}{'_' * 8}")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}|  |")
            print(f"{' ' * 4}||{' ' * 4}--")
            print(f"{' ' * 4}||{' ' * 3}/|\\")
            print(f"{' ' * 4}||{' ' * 4}|")
            print(f"{' ' * 4}||{' ' * 3}/ \\")
            for i in range(0, 2):
                print(f"{' ' * 4}||")
            print(f"{'-' * 20}")

while not win_flag and not lose_flag:
    user_char = input('\n\nNow you should enter a char: ')
    while not user_char.isalpha() or len(user_char) != 1:
        print('You have entered incorrect value!')
        user_char = input('Please, enter just a character: ')
    
    user_char = user_char.lower()
    if user_char in random_word:
        user_guesses.append(user_char)
        display_user_guesses()

        if not 0 in result:
            win_flag = True
            print('\nYour gussess were right so, YOU WIN! :-(\n')
    else:
        wrong_attempt += 1
        display_hangman()

        if wrong_attempt == 6:
            lose_flag = True
            print(f'The word was {random_word} and you can\'t guess it so, YOU LOSE! :-D\n')
    
    
