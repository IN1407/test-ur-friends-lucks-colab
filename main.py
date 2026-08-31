from google.colab import ai
import random

ask = input('do your friends like gambling(y/N): ')

if ask.lower().strip() == 'y':
    print('then they may hate it after this😏')
elif ask.lower().strip() == 'n':
    print('they may hate it more after this')

friend = input("enter your friend's name😏: ")


def fun(friend):
    iq = random.randint(-100000, 1000)

    if 0 <= iq <= 5:
        print(f"{friend}'s IQ: {iq}")
        print(ai.generate_text(
            f'You are an expert at roasting. Roast this person: {friend} '
            f'with IQ: {iq}. Brutality out of 10: 7. '
            f'You must only output the roast. Swear words are allowed.'
        ))

    elif 5 < iq <= 10:
        print(f"{friend}'s IQ: {iq}. bro escaped by an inch")

    elif iq > 10:
        print(f"{friend}'s IQ: {iq}. bro has successfully escaped")

    elif iq < 0:
        print(
            f'{friend}\'s IQ: {iq}. bro is fucking dumb '
            f'i bet he cant solve: "what is the square root of 1"'
        )
        print(ai.generate_text(
            f'You are an expert at roasting. Roast this person: {friend} '
            f'with IQ: {iq}. Brutality out of 10: 10. '
            f'You must only output the roast. Swear words are allowed.'
        ))


fun(friend)

while True:
    choice = input(
        'ask your friend if he wants to go again and test his luck again(y/N): '
    )

    if choice.strip().lower() == 'n':
        print('guess bro had enough')
        break

    elif choice.strip().lower() == 'y':
        next1 = input(
            'yo is your friend sure this will either cause luck or emotional damage(y/N): '
        )

        if next1.strip().lower() == 'n':
            print('where did all that bravery go')
            break

        elif next1.strip().lower() == 'y':
            print('here we go again')
            print('may the python gods be or not be with you')
            fun(friend)
