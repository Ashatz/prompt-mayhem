'''Prompt Mayhem – Image Domain Events'''

# *** imports

# ** infra
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.submission import Submission
from ..interfaces.image import ImageGenerationService
from ..interfaces.moderation import ModerationService
from ..interfaces.submission import SubmissionService

# *** events

# ** event: moderate_prompt
class ModeratePrompt(DomainEvent):
    '''
    Event to moderate a prompt before image generation.
    '''

    # * attribute: moderation_service
    moderation_service: ModerationService

    # * init
    def __init__(self, moderation_service: ModerationService):
        '''
        Initialize the ModeratePrompt event.

        :param moderation_service: The moderation service.
        :type moderation_service: ModerationService
        '''

        # Set the moderation service dependency.
        self.moderation_service = moderation_service

    # * method: execute
    @DomainEvent.parameters_required(['prompt'])
    def execute(self, prompt: str, **kwargs) -> bool:
        '''
        Moderate a prompt for safety.

        :param prompt: The text prompt to moderate.
        :type prompt: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: True if the prompt is safe.
        :rtype: bool
        '''

        # Delegate to the moderation service (raises if flagged).
        return self.moderation_service.check(prompt)


# ** event: generate_image
class GenerateImage(DomainEvent):
    '''
    Event to generate an AI image for a submission.
    '''

    # * attribute: image_service
    image_service: ImageGenerationService

    # * attribute: submission_service
    submission_service: SubmissionService

    # * init
    def __init__(self,
            image_service: ImageGenerationService,
            submission_service: SubmissionService,
        ):
        '''
        Initialize the GenerateImage event.

        :param image_service: The image generation service.
        :type image_service: ImageGenerationService
        :param submission_service: The submission service.
        :type submission_service: SubmissionService
        '''

        # Set dependencies.
        self.image_service = image_service
        self.submission_service = submission_service

    # * method: execute
    @DomainEvent.parameters_required(['submission_id', 'session_id'])
    def execute(self,
            submission_id: str,
            session_id: str,
            **kwargs,
        ) -> str:
        '''
        Generate an image for a submission.

        :param submission_id: The submission identifier.
        :type submission_id: str
        :param session_id: The game session identifier.
        :type session_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: The image file path.
        :rtype: str
        '''

        # Get the submission.
        submission = self.submission_service.get(submission_id)

        # Generate the image.
        image_path = self.image_service.generate(
            prompt=submission.prompt,
            session_id=session_id,
            submission_id=submission_id,
        )

        # Update the submission with the image path.
        updated = Submission(
            id=submission.id,
            round_id=submission.round_id,
            player_id=submission.player_id,
            prompt=submission.prompt,
            image_path=image_path,
            is_original=submission.is_original,
            originality_score=submission.originality_score,
            submitted_at=submission.submitted_at,
        )
        self.submission_service.update(updated)

        # Return the image path.
        return image_path
