'''Prompt Mayhem – Game SQLite Repository'''

# *** imports

# ** core
from typing import List

# ** infra
from tiferet.utils.sqlite import SqliteClient

# ** app
from ..domain.game import GameSession, Round
from ..domain.player import Player
from ..interfaces.game import GameService
from ..mappers.game import (
    GameSessionSqliteObject,
    RoundSqliteObject,
)
from ..mappers.player import PlayerSqliteObject

# *** repos

# ** repo: game_sqlite_repository
class GameSqliteRepository(GameService):
    '''
    SQLite-backed repository implementing the GameService interface.
    '''

    # * attribute: db_path
    db_path: str

    # * init
    def __init__(self, db_path: str = 'app/data/prompt_mayhem.db'):
        '''
        Initialize the game repository.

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

        # Open a connection and create the tables.
        with SqliteClient(path=self.db_path, mode='rwc') as db:
            db.executescript('''
                CREATE TABLE IF NOT EXISTS game_sessions (
                    id TEXT PRIMARY KEY,
                    status TEXT NOT NULL DEFAULT 'lobby',
                    theme TEXT,
                    max_players INTEGER NOT NULL DEFAULT 8,
                    turn_duration INTEGER NOT NULL DEFAULT 30,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS session_players (
                    session_id TEXT NOT NULL,
                    player_id TEXT NOT NULL,
                    PRIMARY KEY (session_id, player_id)
                );
                CREATE TABLE IF NOT EXISTS rounds (
                    id TEXT PRIMARY KEY,
                    session_id TEXT NOT NULL,
                    round_number INTEGER NOT NULL,
                    theme TEXT NOT NULL,
                    current_player_index INTEGER NOT NULL DEFAULT 0,
                    status TEXT NOT NULL DEFAULT 'prompting'
                );
                CREATE TABLE IF NOT EXISTS players (
                    id TEXT PRIMARY KEY,
                    display_name TEXT NOT NULL,
                    is_guest INTEGER NOT NULL DEFAULT 0,
                    total_score INTEGER NOT NULL DEFAULT 0,
                    games_played INTEGER NOT NULL DEFAULT 0
                );
            ''')

    # * method: create_session
    def create_session(self, session: GameSession) -> str:
        '''
        Create a new game session.

        :param session: The game session to create.
        :type session: GameSession
        :return: The session identifier.
        :rtype: str
        '''

        # Convert to transfer object and get row data.
        obj = GameSessionSqliteObject.from_model(session)
        data = obj.to_primitive(role='to_row')

        # Build and execute the insert.
        cols = ', '.join(data.keys())
        placeholders = ', '.join('?' for _ in data)
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                f'INSERT INTO game_sessions ({cols}) VALUES ({placeholders})',
                tuple(data.values()),
            )

        # Return the session ID.
        return session.id

    # * method: get_session
    def get_session(self, session_id: str) -> GameSession:
        '''
        Retrieve a game session by ID.

        :param session_id: The session identifier.
        :type session_id: str
        :return: The game session, or None if not found.
        :rtype: GameSession
        '''

        # Query the session.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT id, status, theme, max_players, turn_duration, created_at '
                'FROM game_sessions WHERE id = ?',
                (session_id,),
            )

        # Return None if not found.
        if not row:
            return None

        # Map row to domain object.
        obj = GameSessionSqliteObject.model_validate(dict(
            id=row[0], status=row[1], theme=row[2],
            max_players=row[3], turn_duration=row[4], created_at=row[5],
        ))
        return obj.map()

    # * method: update_session
    def update_session(self, session: GameSession) -> None:
        '''
        Update an existing game session.

        :param session: The updated game session.
        :type session: GameSession
        '''

        # Execute the update.
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                'UPDATE game_sessions SET status = ?, theme = ? WHERE id = ?',
                (session.status, session.theme, session.id),
            )

    # * method: add_player_to_session
    def add_player_to_session(self, session_id: str, player_id: str) -> None:
        '''
        Add a player to a game session.

        :param session_id: The session identifier.
        :type session_id: str
        :param player_id: The player identifier.
        :type player_id: str
        '''

        # Insert the player-session mapping.
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                'INSERT OR IGNORE INTO session_players (session_id, player_id) VALUES (?, ?)',
                (session_id, player_id),
            )

    # * method: get_session_players
    def get_session_players(self, session_id: str) -> List[Player]:
        '''
        Get all players in a game session.

        :param session_id: The session identifier.
        :type session_id: str
        :return: List of players.
        :rtype: List[Player]
        '''

        # Query players joined to this session.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            rows = db.fetch_all(
                'SELECT p.id, p.display_name, p.is_guest, p.total_score, p.games_played '
                'FROM players p '
                'INNER JOIN session_players sp ON p.id = sp.player_id '
                'WHERE sp.session_id = ?',
                (session_id,),
            )

        # Map rows to domain objects.
        players = []
        for row in rows:
            obj = PlayerSqliteObject.model_validate(dict(
                id=row[0], display_name=row[1], is_guest=bool(row[2]),
                total_score=row[3], games_played=row[4],
            ))
            players.append(obj.map())

        # Return the list.
        return players

    # * method: create_round
    def create_round(self, round: Round) -> str:
        '''
        Create a new round.

        :param round: The round to create.
        :type round: Round
        :return: The round identifier.
        :rtype: str
        '''

        # Convert to transfer object and get row data.
        obj = RoundSqliteObject.from_model(round)
        data = obj.to_primitive(role='to_row')

        # Build and execute the insert.
        cols = ', '.join(data.keys())
        placeholders = ', '.join('?' for _ in data)
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                f'INSERT INTO rounds ({cols}) VALUES ({placeholders})',
                tuple(data.values()),
            )

        # Return the round ID.
        return round.id

    # * method: get_round
    def get_round(self, round_id: str) -> Round:
        '''
        Retrieve a round by ID.

        :param round_id: The round identifier.
        :type round_id: str
        :return: The round, or None if not found.
        :rtype: Round
        '''

        # Query the round.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT id, session_id, round_number, theme, current_player_index, status '
                'FROM rounds WHERE id = ?',
                (round_id,),
            )

        # Return None if not found.
        if not row:
            return None

        # Map row to domain object.
        obj = RoundSqliteObject.model_validate(dict(
            id=row[0], session_id=row[1], round_number=row[2],
            theme=row[3], current_player_index=row[4], status=row[5],
        ))
        return obj.map()

    # * method: update_round
    def update_round(self, round: Round) -> None:
        '''
        Update an existing round.

        :param round: The updated round.
        :type round: Round
        '''

        # Execute the update.
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                'UPDATE rounds SET current_player_index = ?, status = ? WHERE id = ?',
                (round.current_player_index, round.status, round.id),
            )
