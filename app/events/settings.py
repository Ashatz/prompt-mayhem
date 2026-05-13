'''Prompt Mayhem – Event Settings'''

# *** imports

# ** infra
from tiferet.events.settings import DomainEvent

# *** constants

# ** constant: wild_themes
WILD_THEMES = [
    'Cats ruling a corporate office',
    'A pizza that gained sentience',
    'Underwater disco party',
    'Medieval knights at a fast food drive-through',
    'A cactus dating show',
    'Dinosaurs learning to code',
    'A penguin heist movie poster',
    'Aliens reviewing Earth food',
    'A sentient toaster on a road trip',
    'Pirates running a daycare',
    'Robots at a yoga retreat',
    'A giraffe as a secret agent',
    'Mushrooms forming a rock band',
    'A wizard at a laundromat',
    'Hamsters building a space station',
    'A llama fashion show on Mars',
    'Ghosts running a bakery',
    'Squirrels competing in the Olympics',
    'A banana on a first date',
    'Dragons at a pool party',
]

# ** constant: error_codes
GAME_NOT_FOUND_ID = 'GAME_NOT_FOUND'
GAME_FULL_ID = 'GAME_FULL'
PLAYER_NOT_FOUND_ID = 'PLAYER_NOT_FOUND'
ROUND_NOT_ACTIVE_ID = 'ROUND_NOT_ACTIVE'
INVALID_PROMPT_ID = 'INVALID_PROMPT'
PROMPT_FLAGGED_ID = 'PROMPT_FLAGGED'
SELF_VOTE_NOT_ALLOWED_ID = 'SELF_VOTE_NOT_ALLOWED'
ALREADY_VOTED_ID = 'ALREADY_VOTED'
