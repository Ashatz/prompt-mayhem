'''Prompt Mayhem – Random Name Generator'''

# *** imports

# ** core
import random

# *** constants

# ** constant: adjectives
ADJECTIVES = [
    'Chaotic', 'Turbo', 'Cosmic', 'Sneaky', 'Radical',
    'Funky', 'Electric', 'Mystic', 'Wobbling', 'Blazing',
    'Groovy', 'Spicy', 'Crispy', 'Fluffy', 'Chunky',
    'Zappy', 'Crunchy', 'Bouncy', 'Squishy', 'Dizzy',
    'Wacky', 'Jolly', 'Salty', 'Toasty', 'Fizzy',
    'Goofy', 'Zippy', 'Mighty', 'Slippery', 'Nifty',
    'Soggy', 'Tangy', 'Lumpy', 'Peppy', 'Quirky',
    'Rowdy', 'Janky', 'Gnarly', 'Breezy', 'Rusty',
]

# ** constant: nouns
NOUNS = [
    'Penguin', 'Waffle', 'Narwhal', 'Taco', 'Pickle',
    'Potato', 'Walrus', 'Burrito', 'Llama', 'Muffin',
    'Dolphin', 'Pancake', 'Cactus', 'Noodle', 'Biscuit',
    'Pretzel', 'Platypus', 'Dumpling', 'Hamster', 'Nugget',
    'Wombat', 'Crouton', 'Toucan', 'Bagel', 'Hedgehog',
    'Donut', 'Squid', 'Truffle', 'Badger', 'Churro',
    'Gecko', 'Turnip', 'Pelican', 'Falafel', 'Moose',
    'Cupcake', 'Ferret', 'Nacho', 'Otter', 'Scone',
]

# *** utils

# ** util: generate_guest_name
def generate_guest_name() -> str:
    '''
    Generate a random funny guest name.

    :return: A random display name like "Chaotic Penguin".
    :rtype: str
    '''

    # Pick a random adjective and noun.
    adjective = random.choice(ADJECTIVES)
    noun = random.choice(NOUNS)

    # Combine them.
    return f'{adjective} {noun}'
