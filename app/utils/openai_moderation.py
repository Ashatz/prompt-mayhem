'''Prompt Mayhem – OpenAI Moderation Utility'''

# *** imports

# ** infra
from openai import OpenAI
from tiferet.assets.exceptions import TiferetError

# ** app
from ..interfaces.moderation import ModerationService

# *** constants

# ** constant: prompt_flagged_id
PROMPT_FLAGGED_ID = 'PROMPT_FLAGGED'

# *** utils

# ** util: openai_moderator
class OpenAIModerator(ModerationService):
    '''
    OpenAI-backed moderation utility implementing ModerationService.
    '''

    # * attribute: client
    client: OpenAI

    # * init
    def __init__(self):
        '''
        Initialize the moderator.
        '''

        # Initialize the OpenAI client (reads OPENAI_API_KEY from env).
        self.client = OpenAI()

    # * method: check
    def check(self, prompt: str) -> bool:
        '''
        Check if a prompt is safe for image generation.

        :param prompt: The text prompt to moderate.
        :type prompt: str
        :return: True if the prompt is safe.
        :rtype: bool
        :raises TiferetError: PROMPT_FLAGGED if the prompt is unsafe.
        '''

        # Call the moderation API.
        result = self.client.moderations.create(
            input=prompt,
        )

        # Check if any category was flagged.
        if result.results[0].flagged:
            raise TiferetError(
                error_code=PROMPT_FLAGGED_ID,
                prompt=prompt,
            )

        # Return True if safe.
        return True
