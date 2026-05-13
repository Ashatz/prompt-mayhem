'''Prompt Mayhem – Player Mappers'''

# *** imports

# ** core
from typing import Any, ClassVar, Dict

# ** app
from tiferet.mappers.settings import Aggregate, TransferObject
from ..domain.player import Player

# *** mappers

# ** mapper: player_aggregate
class PlayerAggregate(Player, Aggregate):
    '''
    Mutable aggregate for the Player domain object.
    '''

    # * method: update_score
    def update_score(self, delta: int) -> None:
        '''
        Increment the player's lifetime score.

        :param delta: The score increment.
        :type delta: int
        '''

        # Apply the score delta.
        self.total_score = self.total_score + delta

    # * method: increment_games
    def increment_games(self) -> None:
        '''
        Increment the player's games played count.
        '''

        # Increment the games played counter.
        self.games_played = self.games_played + 1


# ** mapper: player_sqlite_object
class PlayerSqliteObject(Player, TransferObject):
    '''
    SQLite transfer object for the Player domain object.
    '''

    # * attribute: _ROLES
    _ROLES: ClassVar[Dict[str, Dict[str, Any]]] = {
        'to_model': {},
        'to_row': {'exclude_none': True},
    }

    # * method: map
    def map(self, **overrides) -> PlayerAggregate:
        '''
        Map to a PlayerAggregate.

        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A PlayerAggregate instance.
        :rtype: PlayerAggregate
        '''

        # Delegate to the base map method.
        return super().map(PlayerAggregate, **overrides)

    # * method: from_model
    @classmethod
    def from_model(cls, player: Player, **overrides) -> 'PlayerSqliteObject':
        '''
        Create a PlayerSqliteObject from a Player model.

        :param player: The source player.
        :type player: Player
        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A PlayerSqliteObject instance.
        :rtype: PlayerSqliteObject
        '''

        # Delegate to the base from_model method.
        return super().from_model(player, **overrides)
