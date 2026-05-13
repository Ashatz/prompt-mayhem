'''Prompt Mayhem – Submission Domain Objects'''

# *** imports

# ** infra
from pydantic import Field

# ** app
from tiferet.domain.settings import DomainObject

# *** models

# ** model: submission
class Submission(DomainObject):
    '''
    A prompt submission from a player during a round.
    '''

    # * attribute: id
    id: str = Field(
        ...,
        description='Unique submission identifier.',
    )

    # * attribute: round_id
    round_id: str = Field(
        ...,
        description='The round this submission belongs to.',
    )

    # * attribute: player_id
    player_id: str = Field(
        ...,
        description='The player who submitted the prompt.',
    )

    # * attribute: prompt
    prompt: str = Field(
        ...,
        description='The text prompt submitted by the player.',
    )

    # * attribute: image_path
    image_path: str | None = Field(
        default=None,
        description='Local path to the generated image.',
    )

    # * attribute: is_original
    is_original: bool = Field(
        default=True,
        description='Whether the prompt was deemed original.',
    )

    # * attribute: originality_score
    originality_score: float = Field(
        default=1.0,
        description='Originality score from 0.0 (duplicate) to 1.0 (fully original).',
    )

    # * attribute: submitted_at
    submitted_at: str = Field(
        ...,
        description='ISO timestamp of submission.',
    )
