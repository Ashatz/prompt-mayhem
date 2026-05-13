'''Prompt Mayhem – OpenAI Image Generation Utility'''

# *** imports

# ** core
import base64
import os
from pathlib import Path

# ** infra
from openai import OpenAI

# ** app
from ..interfaces.image import ImageGenerationService

# *** utils

# ** util: openai_image_generator
class OpenAIImageGenerator(ImageGenerationService):
    '''
    OpenAI-backed image generation utility implementing ImageGenerationService.
    '''

    # * attribute: client
    client: OpenAI

    # * attribute: model
    model: str

    # * attribute: size
    size: str

    # * attribute: quality
    quality: str

    # * attribute: images_dir
    images_dir: str

    # * init
    def __init__(self,
            model: str = 'gpt-image-1',
            size: str = '1024x1024',
            quality: str = 'auto',
            images_dir: str = 'app/images',
        ):
        '''
        Initialize the image generator.

        :param model: The OpenAI image model to use.
        :type model: str
        :param size: The image size.
        :type size: str
        :param quality: The image quality.
        :type quality: str
        :param images_dir: Base directory for saving images.
        :type images_dir: str
        '''

        # Initialize the OpenAI client (reads OPENAI_API_KEY from env).
        self.client = OpenAI()

        # Set configuration.
        self.model = model
        self.size = size
        self.quality = quality
        self.images_dir = images_dir

    # * method: generate
    def generate(self, prompt: str, session_id: str, submission_id: str) -> str:
        '''
        Generate an image from a text prompt.

        :param prompt: The text prompt.
        :type prompt: str
        :param session_id: The game session identifier.
        :type session_id: str
        :param submission_id: The submission identifier.
        :type submission_id: str
        :return: Local file path to the generated image.
        :rtype: str
        '''

        # Create the output directory.
        output_dir = Path(self.images_dir) / session_id
        output_dir.mkdir(parents=True, exist_ok=True)

        # Generate the image via OpenAI.
        result = self.client.images.generate(
            model=self.model,
            prompt=prompt,
            size=self.size,
            quality=self.quality,
            n=1,
        )

        # Decode and save the image.
        image_path = output_dir / f'{submission_id}.png'
        image_bytes = base64.b64decode(result.data[0].b64_json)
        image_path.write_bytes(image_bytes)

        # Return the path as a string.
        return str(image_path)
