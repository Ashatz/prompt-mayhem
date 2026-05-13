'''Prompt Mayhem – Vote Service Interface'''

# *** imports

# ** core
from abc import abstractmethod
from typing import List

# ** app
from tiferet.interfaces.settings import Service
from ..domain.vote import Vote

# *** interfaces

# ** interface: vote_service
class VoteService(Service):
    '''
    Service interface for managing votes.
    '''

    # * method: save
    @abstractmethod
    def save(self, vote: Vote) -> str:
        '''
        Persist a vote.

        :param vote: The vote to save.
        :type vote: Vote
        :return: The vote identifier.
        :rtype: str
        '''
        raise NotImplementedError()

    # * method: get_by_round
    @abstractmethod
    def get_by_round(self, round_id: str) -> List[Vote]:
        '''
        Get all votes for a round.

        :param round_id: The round identifier.
        :type round_id: str
        :return: List of votes.
        :rtype: List[Vote]
        '''
        raise NotImplementedError()

    # * method: has_voted
    @abstractmethod
    def has_voted(self, round_id: str, voter_id: str) -> bool:
        '''
        Check if a player has already voted in a round.

        :param round_id: The round identifier.
        :type round_id: str
        :param voter_id: The voter identifier.
        :type voter_id: str
        :return: True if the player has voted.
        :rtype: bool
        '''
        raise NotImplementedError()
