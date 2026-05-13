'''Prompt Mayhem – Submission Service Interface'''

# *** imports

# ** core
from abc import abstractmethod
from typing import List

# ** app
from tiferet.interfaces.settings import Service
from ..domain.submission import Submission

# *** interfaces

# ** interface: submission_service
class SubmissionService(Service):
    '''
    Service interface for managing prompt submissions.
    '''

    # * method: save
    @abstractmethod
    def save(self, submission: Submission) -> str:
        '''
        Persist a submission.

        :param submission: The submission to save.
        :type submission: Submission
        :return: The submission identifier.
        :rtype: str
        '''
        raise NotImplementedError()

    # * method: get
    @abstractmethod
    def get(self, submission_id: str) -> Submission:
        '''
        Retrieve a submission by ID.

        :param submission_id: The submission identifier.
        :type submission_id: str
        :return: The submission.
        :rtype: Submission
        '''
        raise NotImplementedError()

    # * method: update
    @abstractmethod
    def update(self, submission: Submission) -> None:
        '''
        Update an existing submission.

        :param submission: The updated submission.
        :type submission: Submission
        '''
        raise NotImplementedError()

    # * method: get_by_round
    @abstractmethod
    def get_by_round(self, round_id: str) -> List[Submission]:
        '''
        Get all submissions for a round.

        :param round_id: The round identifier.
        :type round_id: str
        :return: List of submissions.
        :rtype: List[Submission]
        '''
        raise NotImplementedError()
