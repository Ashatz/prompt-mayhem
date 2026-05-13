'''Prompt Mayhem – Vote Domain Objects'''

# *** imports

# ** infra
from pydantic import Field

# ** app
from tiferet.domain.settings import DomainObject

# *** models

# ** model: vote
class Vote(DomainObject):
    '''
    A single anonymous vote cast by a player for a submission.
    '''

    # * attribute: id
    id: str = Field(
        ...,
        description='Unique vote identifier.',
    )

    # * attribute: round_id
    round_id: str = Field(
        ...,
        description='The round this vote belongs to.',
    )

    # * attribute: voter_id
    voter_id: str = Field(
        ...,
        description='The player who cast the vote.',
    )

    # * attribute: submission_id
    submission_id: str = Field(
        ...,
        description='The submission being voted for.',
    )


# ** model: score_entry
class ScoreEntry(DomainObject):
    '''
    A calculated score for a player in a round.
    '''

    # * attribute: player_id
    player_id: str = Field(
        ...,
        description='The player this score belongs to.',
    )

    # * attribute: display_name
    display_name: str = Field(
        ...,
        description='The player display name.',
    )

    # * attribute: votes
    votes: int = Field(
        default=0,
        description='Number of votes received.',
    )

    # * attribute: originality_bonus
    originality_bonus: float = Field(
        default=0.0,
        description='Bonus points for original prompts.',
    )

    # * attribute: speed_bonus
    speed_bonus: float = Field(
        default=0.0,
        description='Bonus points for fast submissions.',
    )

    # * attribute: total
    total: float = Field(
        default=0.0,
        description='Total score for this round.',
    )
