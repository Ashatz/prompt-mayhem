'''Prompt Mayhem – Player Service Interface'''

# *** imports

# ** core
from abc import abstractmethod

# ** app
from tiferet.interfaces.settings import Service
from ..domain.player import Player

# *** interfaces

# ** interface: player_service
class PlayerService(Service):
    '''
    Service interface for managing player profiles.
    '''

    # * method: register
    @abstractmethod
    def register(self, player: Player) -> str:
        '''
        Register a new player.

        :param player: The player to register.
        :type player: Player
        :return: The player identifier.
        :rtype: str
        '''
        raise NotImplementedError()

    # * method: get
    @abstractmethod
    def get(self, player_id: str) -> Player:
        '''
        Retrieve a player by ID.

        :param player_id: The player identifier.
        :type player_id: str
        :return: The player.
        :rtype: Player
        '''
        raise NotImplementedError()

    # * method: exists
    @abstractmethod
    def exists(self, player_id: str) -> bool:
        '''
        Check if a player exists.

        :param player_id: The player identifier.
        :type player_id: str
        :return: True if the player exists.
        :rtype: bool
        '''
        raise NotImplementedError()

    # * method: update_score
    @abstractmethod
    def update_score(self, player_id: str, score_delta: int) -> None:
        '''
        Update a player's lifetime score.

        :param player_id: The player identifier.
        :type player_id: str
        :param score_delta: The score increment.
        :type score_delta: int
        '''
        raise NotImplementedError()
