'''Prompt Mayhem – Player Domain Objects'''

# *** imports

# ** infra
from pydantic import Field

# ** app
from tiferet.domain.settings import DomainObject

# *** models

# ** model: player
class Player(DomainObject):
    '''
    A player in a Prompt Mayhem game session.
    '''

    # * attribute: id
    id: str = Field(
        ...,
        description='Unique player identifier.',
    )

    # * attribute: display_name
    display_name: str = Field(
        ...,
        description='The display name shown during gameplay.',
    )

    # * attribute: is_guest
    is_guest: bool = Field(
        default=False,
        description='Whether this player is a guest (session-only) or saved user.',
    )

    # * attribute: total_score
    total_score: int = Field(
        default=0,
        description='Lifetime cumulative score across all games.',
    )

    # * attribute: games_played
    games_played: int = Field(
        default=0,
        description='Total number of games played.',
    )
