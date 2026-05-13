'''Prompt Mayhem – Player SQLite Repository'''

# *** imports

# ** infra
from tiferet.utils.sqlite import SqliteClient

# ** app
from ..domain.player import Player
from ..interfaces.player import PlayerService
from ..mappers.player import PlayerSqliteObject

# *** repos

# ** repo: player_sqlite_repository
class PlayerSqliteRepository(PlayerService):
    '''
    SQLite-backed repository implementing the PlayerService interface.
    '''

    # * attribute: db_path
    db_path: str

    # * init
    def __init__(self, db_path: str = 'app/data/prompt_mayhem.db'):
        '''
        Initialize the player repository.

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
                CREATE TABLE IF NOT EXISTS players (
                    id TEXT PRIMARY KEY,
                    display_name TEXT NOT NULL,
                    is_guest INTEGER NOT NULL DEFAULT 0,
                    total_score INTEGER NOT NULL DEFAULT 0,
                    games_played INTEGER NOT NULL DEFAULT 0
                );
            ''')

    # * method: register
    def register(self, player: Player) -> str:
        '''
        Register a new player.

        :param player: The player to register.
        :type player: Player
        :return: The player identifier.
        :rtype: str
        '''

        # Convert to transfer object and get row data.
        obj = PlayerSqliteObject.from_model(player)
        data = obj.to_primitive(role='to_row')

        # Store is_guest as integer for SQLite.
        if 'is_guest' in data:
            data['is_guest'] = int(data['is_guest'])

        # Build and execute the insert.
        cols = ', '.join(data.keys())
        placeholders = ', '.join('?' for _ in data)
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                f'INSERT OR REPLACE INTO players ({cols}) VALUES ({placeholders})',
                tuple(data.values()),
            )

        # Return the player ID.
        return player.id

    # * method: get
    def get(self, player_id: str) -> Player:
        '''
        Retrieve a player by ID.

        :param player_id: The player identifier.
        :type player_id: str
        :return: The player, or None if not found.
        :rtype: Player
        '''

        # Query the player.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT id, display_name, is_guest, total_score, games_played '
                'FROM players WHERE id = ?',
                (player_id,),
            )

        # Return None if not found.
        if not row:
            return None

        # Map row to domain object.
        obj = PlayerSqliteObject.model_validate(dict(
            id=row[0], display_name=row[1], is_guest=bool(row[2]),
            total_score=row[3], games_played=row[4],
        ))
        return obj.map()

    # * method: exists
    def exists(self, player_id: str) -> bool:
        '''
        Check if a player exists.

        :param player_id: The player identifier.
        :type player_id: str
        :return: True if the player exists.
        :rtype: bool
        '''

        # Check for existence.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT 1 FROM players WHERE id = ?',
                (player_id,),
            )

        # Return the result.
        return row is not None

    # * method: update_score
    def update_score(self, player_id: str, score_delta: int) -> None:
        '''
        Update a player's lifetime score.

        :param player_id: The player identifier.
        :type player_id: str
        :param score_delta: The score increment.
        :type score_delta: int
        '''

        # Increment the score and games played.
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                'UPDATE players SET total_score = total_score + ?, '
                'games_played = games_played + 1 WHERE id = ?',
                (score_delta, player_id),
            )
