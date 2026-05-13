'''Prompt Mayhem – Vote SQLite Repository'''

# *** imports

# ** core
from typing import List

# ** infra
from tiferet.utils.sqlite import SqliteClient

# ** app
from ..domain.vote import Vote
from ..interfaces.vote import VoteService
from ..mappers.vote import VoteSqliteObject

# *** repos

# ** repo: vote_sqlite_repository
class VoteSqliteRepository(VoteService):
    '''
    SQLite-backed repository implementing the VoteService interface.
    '''

    # * attribute: db_path
    db_path: str

    # * init
    def __init__(self, db_path: str = 'app/data/prompt_mayhem.db'):
        '''
        Initialize the vote repository.

        :param db_path: Path to the SQLite database file.
        :type db_path: str
        '''

        # Set the database path.
        self.db_path = db_path

        # Initialize the database tables.
        self._init_tables()

    # * method: _init_tables
    def _init_tables(self) -> None:
        '''
        Create database tables if they do not exist.
        '''

        # Ensure the data directory exists.
        import os
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        # Open a connection and create the table.
        with SqliteClient(path=self.db_path, mode='rwc') as db:
            db.executescript('''
                CREATE TABLE IF NOT EXISTS votes (
                    id TEXT PRIMARY KEY,
                    round_id TEXT NOT NULL,
                    voter_id TEXT NOT NULL,
                    submission_id TEXT NOT NULL,
                    UNIQUE(round_id, voter_id)
                );
            ''')

    # * method: save
    def save(self, vote: Vote) -> str:
        '''
        Persist a vote.

        :param vote: The vote to save.
        :type vote: Vote
        :return: The vote identifier.
        :rtype: str
        '''

        # Convert to transfer object and get row data.
        obj = VoteSqliteObject.from_model(vote)
        data = obj.to_primitive(role='to_row')

        # Build and execute the insert.
        cols = ', '.join(data.keys())
        placeholders = ', '.join('?' for _ in data)
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                f'INSERT INTO votes ({cols}) VALUES ({placeholders})',
                tuple(data.values()),
            )

        # Return the vote ID.
        return vote.id

    # * method: get_by_round
    def get_by_round(self, round_id: str) -> List[Vote]:
        '''
        Get all votes for a round.

        :param round_id: The round identifier.
        :type round_id: str
        :return: List of votes.
        :rtype: List[Vote]
        '''

        # Query votes for the round.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            rows = db.fetch_all(
                'SELECT id, round_id, voter_id, submission_id '
                'FROM votes WHERE round_id = ?',
                (round_id,),
            )

        # Map rows to domain objects.
        votes = []
        for row in rows:
            obj = VoteSqliteObject.model_validate(dict(
                id=row[0], round_id=row[1], voter_id=row[2], submission_id=row[3],
            ))
            votes.append(obj.map())

        # Return the list.
        return votes

    # * method: has_voted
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

        # Check for an existing vote.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT 1 FROM votes WHERE round_id = ? AND voter_id = ?',
                (round_id, voter_id),
            )

        # Return the result.
        return row is not None
