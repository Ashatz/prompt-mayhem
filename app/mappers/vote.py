'''Prompt Mayhem – Vote Mappers'''

# *** imports

# ** core
from typing import Any, ClassVar, Dict

# ** app
from tiferet.mappers.settings import Aggregate, TransferObject
from ..domain.vote import Vote

# *** mappers

# ** mapper: vote_aggregate
class VoteAggregate(Vote, Aggregate):
    '''
    Aggregate for the Vote domain object.
    Votes are immutable once cast, so no mutation methods are needed.
    '''

    pass


# ** mapper: vote_sqlite_object
class VoteSqliteObject(Vote, TransferObject):
    '''
    SQLite transfer object for the Vote domain object.
    '''

    # * attribute: _ROLES
    _ROLES: ClassVar[Dict[str, Dict[str, Any]]] = {
        'to_model': {},
        'to_row': {'exclude_none': True},
    }

    # * method: map
    def map(self, **overrides) -> VoteAggregate:
        '''
        Map to a VoteAggregate.

        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A VoteAggregate instance.
        :rtype: VoteAggregate
        '''

        # Delegate to the base map method.
        return super().map(VoteAggregate, **overrides)

    # * method: from_model
    @classmethod
    def from_model(cls, vote: Vote, **overrides) -> 'VoteSqliteObject':
        '''
        Create a VoteSqliteObject from a Vote model.

        :param vote: The source vote.
        :type vote: Vote
        :param overrides: Additional keyword arguments.
        :type overrides: dict
        :return: A VoteSqliteObject instance.
        :rtype: VoteSqliteObject
        '''

        # Delegate to the base from_model method.
        return super().from_model(vote, **overrides)
