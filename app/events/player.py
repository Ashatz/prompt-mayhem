'''Prompt Mayhem – Player Domain Events'''

# *** imports

# ** core
import uuid

# ** infra
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.player import Player
from ..interfaces.game import GameService
from ..interfaces.player import PlayerService
from ..utils.names import generate_guest_name
from .settings import GAME_NOT_FOUND_ID, GAME_FULL_ID

# *** events

# ** event: register_player
class RegisterPlayer(DomainEvent):
    '''
    Event to register a new saved user profile.
    '''

    # * attribute: player_service
    player_service: PlayerService

    # * init
    def __init__(self, player_service: PlayerService):
        '''
        Initialize the RegisterPlayer event.

        :param player_service: The player service.
        :type player_service: PlayerService
        '''

        # Set the player service dependency.
        self.player_service = player_service

    # * method: execute
    @DomainEvent.parameters_required(['display_name'])
    def execute(self, display_name: str, **kwargs) -> str:
        '''
        Register a new player.

        :param display_name: The player display name.
        :type display_name: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: The player identifier.
        :rtype: str
        '''

        # Generate a player ID.
        player_id = str(uuid.uuid4())

        # Create and persist the player.
        player = Player(
            id=player_id,
            display_name=display_name,
            is_guest=False,
        )
        self.player_service.register(player)

        # Return the player ID.
        return player_id


# ** event: join_game
class JoinGame(DomainEvent):
    '''
    Event to add a player to a game session.
    '''

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self, game_service: GameService):
        '''
        Initialize the JoinGame event.

        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set the game service dependency.
        self.game_service = game_service

    # * method: execute
    @DomainEvent.parameters_required(['session_id', 'player_id'])
    def execute(self, session_id: str, player_id: str, **kwargs) -> None:
        '''
        Add a player to the game session.

        :param session_id: The game session identifier.
        :type session_id: str
        :param player_id: The player identifier.
        :type player_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        '''

        # Get the session and verify it exists.
        session = self.game_service.get_session(session_id)
        self.verify(
            expression=session is not None,
            error_code=GAME_NOT_FOUND_ID,
            session_id=session_id,
        )

        # Verify the session is not full.
        players = self.game_service.get_session_players(session_id)
        self.verify(
            expression=len(players) < session.max_players,
            error_code=GAME_FULL_ID,
            session_id=session_id,
            max_players=session.max_players,
        )

        # Add the player to the session.
        self.game_service.add_player_to_session(session_id, player_id)


# ** event: generate_guest_name
class GenerateGuestName(DomainEvent):
    '''
    Event to generate a random funny guest name.
    '''

    # * method: execute
    def execute(self, **kwargs) -> str:
        '''
        Generate a random guest display name.

        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: A random display name.
        :rtype: str
        '''

        # Generate and return a guest name.
        return generate_guest_name()
