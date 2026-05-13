'''Prompt Mayhem – Game Service Interface'''

# *** imports

# ** core
from abc import abstractmethod
from typing import List

# ** app
from tiferet.interfaces.settings import Service
from ..domain.game import GameSession, Round
from ..domain.player import Player

# *** interfaces

# ** interface: game_service
class GameService(Service):
    '''
    Service interface for managing game sessions and rounds.
    '''

    # * method: create_session
    @abstractmethod
    def create_session(self, session: GameSession) -> str:
        '''
        Create a new game session.

        :param session: The game session to create.
        :type session: GameSession
        :return: The session identifier.
        :rtype: str
        '''
        raise NotImplementedError()

    # * method: get_session
    @abstractmethod
    def get_session(self, session_id: str) -> GameSession:
        '''
        Retrieve a game session by ID.

        :param session_id: The session identifier.
        :type session_id: str
        :return: The game session.
        :rtype: GameSession
        '''
        raise NotImplementedError()

    # * method: update_session
    @abstractmethod
    def update_session(self, session: GameSession) -> None:
        '''
        Update an existing game session.

        :param session: The updated game session.
        :type session: GameSession
        '''
        raise NotImplementedError()

    # * method: add_player_to_session
    @abstractmethod
    def add_player_to_session(self, session_id: str, player_id: str) -> None:
        '''
        Add a player to a game session.

        :param session_id: The session identifier.
        :type session_id: str
        :param player_id: The player identifier.
        :type player_id: str
        '''
        raise NotImplementedError()

    # * method: get_session_players
    @abstractmethod
    def get_session_players(self, session_id: str) -> List[Player]:
        '''
        Get all players in a game session.

        :param session_id: The session identifier.
        :type session_id: str
        :return: List of players.
        :rtype: List[Player]
        '''
        raise NotImplementedError()

    # * method: create_round
    @abstractmethod
    def create_round(self, round: Round) -> str:
        '''
        Create a new round within a session.

        :param round: The round to create.
        :type round: Round
        :return: The round identifier.
        :rtype: str
        '''
        raise NotImplementedError()

    # * method: get_round
    @abstractmethod
    def get_round(self, round_id: str) -> Round:
        '''
        Retrieve a round by ID.

        :param round_id: The round identifier.
        :type round_id: str
        :return: The round.
        :rtype: Round
        '''
        raise NotImplementedError()

    # * method: update_round
    @abstractmethod
    def update_round(self, round: Round) -> None:
        '''
        Update an existing round.

        :param round: The updated round.
        :type round: Round
        '''
        raise NotImplementedError()
