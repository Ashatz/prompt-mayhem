'''Prompt Mayhem – Game Mappers'''

# *** imports

# ** core
from typing import Any, ClassVar, Dict

# ** app
from tiferet.mappers.settings import Aggregate, TransferObject
from ..domain.game import GameSession, Round

# *** mappers

# ** mapper: game_session_aggregate
class GameSessionAggregate(GameSession, Aggregate):
    '''
    Mutable aggregate for the GameSession domain object.
    '''

    # * method: set_status
    def set_status(self, status: str) -> None:
        '''
        Update the session status.

        :param status: The new status (lobby, active, finished).
        :type status: str
        '''

        # Apply the status change.
        self.status = status

    # * method: set_theme
    def set_theme(self, theme: str) -> None:
        '''
        Set the session theme.

        :param theme: The wild theme.
        :type theme: str
        '''

        # Apply the theme.
        self.theme = theme


# ** mapper: game_session_sqlite_object
class GameSessionSqliteObject(GameSession, TransferObject):
    '''
    SQLite transfer object for the GameSession domain object.
    '''

    # * attribute: _ROLES
    _ROLES: ClassVar[Dict[str, Dict[str, Any]]] = {
        'to_model': {},
        'to_row': {'exclude_none': True},
    }

    # * method: map
    def map(self, **overrides) -> GameSessionAggregate:
        '''
        Map to a GameSessionAggregate.

        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A GameSessionAggregate instance.
        :rtype: GameSessionAggregate
        '''

        # Delegate to the base map method.
        return super().map(GameSessionAggregate, **overrides)

    # * method: from_model
    @classmethod
    def from_model(cls, session: GameSession, **overrides) -> 'GameSessionSqliteObject':
        '''
        Create a GameSessionSqliteObject from a GameSession model.

        :param session: The source game session.
        :type session: GameSession
        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A GameSessionSqliteObject instance.
        :rtype: GameSessionSqliteObject
        '''

        # Delegate to the base from_model method.
        return super().from_model(session, **overrides)


# ** mapper: round_aggregate
class RoundAggregate(Round, Aggregate):
    '''
    Mutable aggregate for the Round domain object.
    '''

    # * method: advance_player
    def advance_player(self) -> None:
        '''
        Advance to the next player in the turn order.
        '''

        # Increment the current player index.
        self.current_player_index = self.current_player_index + 1

    # * method: set_status
    def set_status(self, status: str) -> None:
        '''
        Update the round status.

        :param status: The new status (prompting, generating, voting, complete).
        :type status: str
        '''

        # Apply the status change.
        self.status = status


# ** mapper: round_sqlite_object
class RoundSqliteObject(Round, TransferObject):
    '''
    SQLite transfer object for the Round domain object.
    '''

    # * attribute: _ROLES
    _ROLES: ClassVar[Dict[str, Dict[str, Any]]] = {
        'to_model': {},
        'to_row': {'exclude_none': True},
    }

    # * method: map
    def map(self, **overrides) -> RoundAggregate:
        '''
        Map to a RoundAggregate.

        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A RoundAggregate instance.
        :rtype: RoundAggregate
        '''

        # Delegate to the base map method.
        return super().map(RoundAggregate, **overrides)

    # * method: from_model
    @classmethod
    def from_model(cls, round: Round, **overrides) -> 'RoundSqliteObject':
        '''
        Create a RoundSqliteObject from a Round model.

        :param round: The source round.
        :type round: Round
        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A RoundSqliteObject instance.
        :rtype: RoundSqliteObject
        '''

        # Delegate to the base from_model method.
        return super().from_model(round, **overrides)
