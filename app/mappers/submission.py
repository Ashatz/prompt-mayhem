'''Prompt Mayhem – Submission Mappers'''

# *** imports

# ** core
from typing import Any, ClassVar, Dict

# ** app
from tiferet.mappers.settings import Aggregate, TransferObject
from ..domain.submission import Submission

# *** mappers

# ** mapper: submission_aggregate
class SubmissionAggregate(Submission, Aggregate):
    '''
    Mutable aggregate for the Submission domain object.
    '''

    # * method: set_image_path
    def set_image_path(self, path: str) -> None:
        '''
        Set the generated image path.

        :param path: The local file path to the image.
        :type path: str
        '''

        # Apply the image path.
        self.image_path = path

    # * method: set_originality
    def set_originality(self, is_original: bool, score: float) -> None:
        '''
        Set the originality status and score.

        :param is_original: Whether the prompt is original.
        :type is_original: bool
        :param score: The originality score (0.0 to 1.0).
        :type score: float
        '''

        # Apply the originality values.
        self.is_original = is_original
        self.originality_score = score


# ** mapper: submission_sqlite_object
class SubmissionSqliteObject(Submission, TransferObject):
    '''
    SQLite transfer object for the Submission domain object.
    '''

    # * attribute: _ROLES
    _ROLES: ClassVar[Dict[str, Dict[str, Any]]] = {
        'to_model': {},
        'to_row': {'exclude_none': True},
    }

    # * method: map
    def map(self, **overrides) -> SubmissionAggregate:
        '''
        Map to a SubmissionAggregate.

        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A SubmissionAggregate instance.
        :rtype: SubmissionAggregate
        '''

        # Delegate to the base map method.
        return super().map(SubmissionAggregate, **overrides)

    # * method: from_model
    @classmethod
    def from_model(cls, submission: Submission, **overrides) -> 'SubmissionSqliteObject':
        '''
        Create a SubmissionSqliteObject from a Submission model.

        :param submission: The source submission.
        :type submission: Submission
        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A SubmissionSqliteObject instance.
        :rtype: SubmissionSqliteObject
        '''

        # Delegate to the base from_model method.
        return super().from_model(submission, **overrides)
