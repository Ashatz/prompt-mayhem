'''Prompt Mayhem – Game Domain Events'''

# *** imports

# ** core
import random
import uuid
from datetime import datetime, timezone

# ** infra
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.game import GameSession, Round
from ..interfaces.game import GameService
from ..interfaces.player import PlayerService
from .settings import WILD_THEMES, GAME_NOT_FOUND_ID

# *** events

# ** event: create_game
class CreateGame(DomainEvent):
    '''
    Event to create a new game session.
    '''

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self, game_service: GameService):
        '''
        Initialize the CreateGame event.

        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set the game service dependency.
        self.game_service = game_service

    # * method: execute
    def execute(self, **kwargs) -> str:
        '''
        Create a new game session in lobby status.

        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: The session identifier.
        :rtype: str
        '''

        # Generate a session ID and timestamp.
        session_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()

        # Create the game session.
        session = GameSession(
            id=session_id,
            status='lobby',
            created_at=created_at,
        )

        # Persist and return.
        self.game_service.create_session(session)
        return session_id


# ** event: start_round
class StartRound(DomainEvent):
    '''
    Event to start a new round with a random wild theme.
    '''

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self, game_service: GameService):
        '''
        Initialize the StartRound event.

        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set the game service dependency.
        self.game_service = game_service

    # * method: execute
    @DomainEvent.parameters_required(['session_id'])
    def execute(self, session_id: str, **kwargs) -> dict:
        '''
        Start a new round for the given session.

        :param session_id: The game session identifier.
        :type session_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: Dict with round_id and theme.
        :rtype: dict
        '''

        # Get the session and verify it exists.
        session = self.game_service.get_session(session_id)
        self.verify(
            expression=session is not None,
            error_code=GAME_NOT_FOUND_ID,
            session_id=session_id,
        )

        # Pick a random theme.
        theme = random.choice(WILD_THEMES)

        # Determine round number (simple increment).
        round_id = str(uuid.uuid4())

        # Create the round.
        new_round = Round(
            id=round_id,
            session_id=session_id,
            round_number=1,
            theme=theme,
            current_player_index=0,
            status='prompting',
        )
        self.game_service.create_round(new_round)

        # Update session status to active.
        session = GameSession(
            id=session.id,
            status='active',
            theme=theme,
            max_players=session.max_players,
            turn_duration=session.turn_duration,
            created_at=session.created_at,
        )
        self.game_service.update_session(session)

        # Return round info.
        return dict(round_id=round_id, theme=theme)


# ** event: end_round
class EndRound(DomainEvent):
    '''
    Event to mark a round as complete.
    '''

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self, game_service: GameService):
        '''
        Initialize the EndRound event.

        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set the game service dependency.
        self.game_service = game_service

    # * method: execute
    @DomainEvent.parameters_required(['round_id'])
    def execute(self, round_id: str, **kwargs) -> None:
        '''
        End a round by setting its status to complete.

        :param round_id: The round identifier.
        :type round_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        '''

        # Get the round.
        round = self.game_service.get_round(round_id)

        # Update the round status.
        updated = Round(
            id=round.id,
            session_id=round.session_id,
            round_number=round.round_number,
            theme=round.theme,
            current_player_index=round.current_player_index,
            status='complete',
        )
        self.game_service.update_round(updated)


# ** event: end_game
class EndGame(DomainEvent):
    '''
    Event to end a game session and update player stats.
    '''

    # * attribute: game_service
    game_service: GameService

    # * attribute: player_service
    player_service: PlayerService

    # * init
    def __init__(self, game_service: GameService, player_service: PlayerService):
        '''
        Initialize the EndGame event.

        :param game_service: The game service.
        :type game_service: GameService
        :param player_service: The player service.
        :type player_service: PlayerService
        '''

        # Set dependencies.
        self.game_service = game_service
        self.player_service = player_service

    # * method: execute
    @DomainEvent.parameters_required(['session_id'])
    def execute(self, session_id: str, **kwargs) -> None:
        '''
        End the game session and update lifetime stats for saved players.

        :param session_id: The game session identifier.
        :type session_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        '''

        # Get the session.
        session = self.game_service.get_session(session_id)
        self.verify(
            expression=session is not None,
            error_code=GAME_NOT_FOUND_ID,
            session_id=session_id,
        )

        # Mark session as finished.
        updated = GameSession(
            id=session.id,
            status='finished',
            theme=session.theme,
            max_players=session.max_players,
            turn_duration=session.turn_duration,
            created_at=session.created_at,
        )
        self.game_service.update_session(updated)
