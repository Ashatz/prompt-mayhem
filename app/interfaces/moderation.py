'''Prompt Mayhem – Moderation Service Interface'''

# *** imports

# ** core
from abc import abstractmethod

# ** app
from tiferet.interfaces.settings import Service

# *** interfaces

# ** interface: moderation_service
class ModerationService(Service):
    '''
    Service interface for content moderation.
    '''

    # * method: check
    @abstractmethod
    def check(self, prompt: str) -> bool:
        '''
        Check if a prompt is safe for image generation.

        :param prompt: The text prompt to moderate.
        :type prompt: str
        :return: True if the prompt is safe.
        :rtype: bool
        :raises TiferetError: PROMPT_FLAGGED if the prompt is unsafe.
        '''
        raise NotImplementedError()
