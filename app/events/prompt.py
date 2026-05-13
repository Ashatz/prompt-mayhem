'''Prompt Mayhem – Prompt Domain Events'''

# *** imports

# ** core
import uuid
from datetime import datetime, timezone

# ** infra
from thefuzz import fuzz
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.submission import Submission
from ..interfaces.submission import SubmissionService
from .settings import INVALID_PROMPT_ID

# *** events

# ** event: submit_prompt
class SubmitPrompt(DomainEvent):
    '''
    Event to submit a prompt for the current round.
    '''

    # * attribute: submission_service
    submission_service: SubmissionService

    # * init
    def __init__(self, submission_service: SubmissionService):
        '''
        Initialize the SubmitPrompt event.

        :param submission_service: The submission service.
        :type submission_service: SubmissionService
        '''

        # Set the submission service dependency.
        self.submission_service = submission_service

    # * method: execute
    @DomainEvent.parameters_required(['round_id', 'player_id', 'prompt'])
    def execute(self,
            round_id: str,
            player_id: str,
            prompt: str,
            **kwargs,
        ) -> str:
        '''
        Submit a prompt.

        :param round_id: The round identifier.
        :type round_id: str
        :param player_id: The player identifier.
        :type player_id: str
        :param prompt: The text prompt.
        :type prompt: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: The submission identifier.
        :rtype: str
        '''

        # Validate the prompt is not empty.
        self.verify(
            expression=len(prompt.strip()) > 0,
            error_code=INVALID_PROMPT_ID,
            prompt=prompt,
        )

        # Create and save the submission.
        submission_id = str(uuid.uuid4())
        submission = Submission(
            id=submission_id,
            round_id=round_id,
            player_id=player_id,
            prompt=prompt.strip(),
            submitted_at=datetime.now(timezone.utc).isoformat(),
        )
        self.submission_service.save(submission)

        # Return the submission ID.
        return submission_id


# ** event: detect_originality
class DetectOriginality(DomainEvent):
    '''
    Event to detect prompt originality using exact and fuzzy matching.
    '''

    # * attribute: submission_service
    submission_service: SubmissionService

    # * init
    def __init__(self, submission_service: SubmissionService):
        '''
        Initialize the DetectOriginality event.

        :param submission_service: The submission service.
        :type submission_service: SubmissionService
        '''

        # Set the submission service dependency.
        self.submission_service = submission_service

    # * method: execute
    @DomainEvent.parameters_required(['round_id', 'submission_id'])
    def execute(self,
            round_id: str,
            submission_id: str,
            **kwargs,
        ) -> dict:
        '''
        Detect originality of a submission against other round submissions.

        :param round_id: The round identifier.
        :type round_id: str
        :param submission_id: The submission to check.
        :type submission_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: Dict with is_original and originality_score.
        :rtype: dict
        '''

        # Get the target submission.
        target = self.submission_service.get(submission_id)

        # Get all other submissions in this round.
        all_submissions = self.submission_service.get_by_round(round_id)
        others = [s for s in all_submissions if s.id != submission_id]

        # If no other submissions, it's fully original.
        if not others:
            return dict(is_original=True, originality_score=1.0)

        # Compare against each other submission.
        max_similarity = 0.0
        target_lower = target.prompt.lower()
        for other in others:
            other_lower = other.prompt.lower()

            # Exact match check.
            if target_lower == other_lower:
                max_similarity = 100.0
                break

            # Fuzzy match.
            ratio = fuzz.ratio(target_lower, other_lower)
            max_similarity = max(max_similarity, ratio)

        # Calculate originality score (0.0 = duplicate, 1.0 = fully original).
        originality_score = max(0.0, (100.0 - max_similarity) / 100.0)
        is_original = originality_score > 0.3

        # Update the submission.
        updated = Submission(
            id=target.id,
            round_id=target.round_id,
            player_id=target.player_id,
            prompt=target.prompt,
            image_path=target.image_path,
            is_original=is_original,
            originality_score=originality_score,
            submitted_at=target.submitted_at,
        )
        self.submission_service.update(updated)

        # Return the result.
        return dict(is_original=is_original, originality_score=originality_score)
