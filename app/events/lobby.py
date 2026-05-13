'''Prompt Mayhem – Lobby Domain Events'''

# *** imports

# ** core
from typing import List

# ** infra
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.player import Player
from ..interfaces.game import GameService

# *** events

# ** event: get_session_players
class GetSessionPlayers(DomainEvent):
    '''
    Event to retrieve all players in a game session.
    '''

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self, game_service: GameService):
        '''
        Initialize the GetSessionPlayers event.

        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set the game service dependency.
        self.game_service = game_service

    # * method: execute
    @DomainEvent.parameters_required(['session_id'])
    def execute(self, session_id: str, **kwargs) -> List[Player]:
        '''
        Get all players in a session.

        :param session_id: The game session identifier.
        :type session_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: List of players.
        :rtype: List[Player]
        '''

        # Return the players from the game service.
        return self.game_service.get_session_players(session_id)
