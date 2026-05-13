'''Prompt Mayhem – Game Domain Objects'''

# *** imports

# ** infra
from pydantic import Field

# ** app
from tiferet.domain.settings import DomainObject

# *** models

# ** model: game_session
class GameSession(DomainObject):
    '''
    A game session representing one play-through of Prompt Mayhem.
    '''

    # * attribute: id
    id: str = Field(
        ...,
        description='Unique session identifier.',
    )

    # * attribute: status
    status: str = Field(
        default='lobby',
        description='Session status: lobby, active, or finished.',
    )

    # * attribute: theme
    theme: str | None = Field(
        default=None,
        description='The wild theme for the current session.',
    )

    # * attribute: max_players
    max_players: int = Field(
        default=8,
        description='Maximum number of players allowed.',
    )

    # * attribute: turn_duration
    turn_duration: int = Field(
        default=30,
        description='Seconds each player has to submit a prompt.',
    )

    # * attribute: created_at
    created_at: str = Field(
        ...,
        description='ISO timestamp of session creation.',
    )


# ** model: round
class Round(DomainObject):
    '''
    A single round within a game session.
    '''

    # * attribute: id
    id: str = Field(
        ...,
        description='Unique round identifier.',
    )

    # * attribute: session_id
    session_id: str = Field(
        ...,
        description='The parent game session identifier.',
    )

    # * attribute: round_number
    round_number: int = Field(
        ...,
        description='The ordinal number of this round within the session.',
    )

    # * attribute: theme
    theme: str = Field(
        ...,
        description='The wild theme for this round.',
    )

    # * attribute: current_player_index
    current_player_index: int = Field(
        default=0,
        description='Index of the player whose turn it is.',
    )

    # * attribute: status
    status: str = Field(
        default='prompting',
        description='Round status: prompting, generating, voting, or complete.',
    )
