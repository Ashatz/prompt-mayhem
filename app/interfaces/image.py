'''Prompt Mayhem – Image Generation Service Interface'''

# *** imports

# ** core
from abc import abstractmethod

# ** app
from tiferet.interfaces.settings import Service

# *** interfaces

# ** interface: image_generation_service
class ImageGenerationService(Service):
    '''
    Service interface for AI image generation.
    '''

    # * method: generate
    @abstractmethod
    def generate(self, prompt: str, session_id: str, submission_id: str) -> str:
        '''
        Generate an image from a text prompt.

        :param prompt: The text prompt.
        :type prompt: str
        :param session_id: The game session identifier (for file organization).
        :type session_id: str
        :param submission_id: The submission identifier (for file naming).
        :type submission_id: str
        :return: Local file path to the generated image.
        :rtype: str
        '''
        raise NotImplementedError()
