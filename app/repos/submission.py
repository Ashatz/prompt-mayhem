'''Prompt Mayhem – Submission SQLite Repository'''

# *** imports

# ** core
from typing import List

# ** infra
from tiferet.utils.sqlite import SqliteClient

# ** app
from ..domain.submission import Submission
from ..interfaces.submission import SubmissionService
from ..mappers.submission import SubmissionSqliteObject

# *** repos

# ** repo: submission_sqlite_repository
class SubmissionSqliteRepository(SubmissionService):
    '''
    SQLite-backed repository implementing the SubmissionService interface.
    '''

    # * attribute: db_path
    db_path: str

    # * init
    def __init__(self, db_path: str = 'app/data/prompt_mayhem.db'):
        '''
        Initialize the submission repository.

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
                CREATE TABLE IF NOT EXISTS submissions (
                    id TEXT PRIMARY KEY,
                    round_id TEXT NOT NULL,
                    player_id TEXT NOT NULL,
                    prompt TEXT NOT NULL,
                    image_path TEXT,
                    is_original INTEGER NOT NULL DEFAULT 1,
                    originality_score REAL NOT NULL DEFAULT 1.0,
                    submitted_at TEXT NOT NULL
                );
            ''')

    # * method: save
    def save(self, submission: Submission) -> str:
        '''
        Persist a submission.

        :param submission: The submission to save.
        :type submission: Submission
        :return: The submission identifier.
        :rtype: str
        '''

        # Convert to transfer object and get row data.
        obj = SubmissionSqliteObject.from_model(submission)
        data = obj.to_primitive(role='to_row')

        # Store is_original as integer for SQLite.
        if 'is_original' in data:
            data['is_original'] = int(data['is_original'])

        # Build and execute the insert.
        cols = ', '.join(data.keys())
        placeholders = ', '.join('?' for _ in data)
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                f'INSERT INTO submissions ({cols}) VALUES ({placeholders})',
                tuple(data.values()),
            )

        # Return the submission ID.
        return submission.id

    # * method: get
    def get(self, submission_id: str) -> Submission:
        '''
        Retrieve a submission by ID.

        :param submission_id: The submission identifier.
        :type submission_id: str
        :return: The submission, or None if not found.
        :rtype: Submission
        '''

        # Query the submission.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            row = db.fetch_one(
                'SELECT id, round_id, player_id, prompt, image_path, '
                'is_original, originality_score, submitted_at '
                'FROM submissions WHERE id = ?',
                (submission_id,),
            )

        # Return None if not found.
        if not row:
            return None

        # Map row to domain object.
        obj = SubmissionSqliteObject.model_validate(dict(
            id=row[0], round_id=row[1], player_id=row[2], prompt=row[3],
            image_path=row[4], is_original=bool(row[5]),
            originality_score=row[6], submitted_at=row[7],
        ))
        return obj.map()

    # * method: update
    def update(self, submission: Submission) -> None:
        '''
        Update an existing submission.

        :param submission: The updated submission.
        :type submission: Submission
        '''

        # Execute the update.
        with SqliteClient(path=self.db_path, mode='rw') as db:
            db.execute(
                'UPDATE submissions SET image_path = ?, is_original = ?, '
                'originality_score = ? WHERE id = ?',
                (submission.image_path, int(submission.is_original),
                 submission.originality_score, submission.id),
            )

    # * method: get_by_round
    def get_by_round(self, round_id: str) -> List[Submission]:
        '''
        Get all submissions for a round.

        :param round_id: The round identifier.
        :type round_id: str
        :return: List of submissions.
        :rtype: List[Submission]
        '''

        # Query submissions for the round.
        with SqliteClient(path=self.db_path, mode='ro') as db:
            rows = db.fetch_all(
                'SELECT id, round_id, player_id, prompt, image_path, '
                'is_original, originality_score, submitted_at '
                'FROM submissions WHERE round_id = ? ORDER BY submitted_at',
                (round_id,),
            )

        # Map rows to domain objects.
        submissions = []
        for row in rows:
            obj = SubmissionSqliteObject.model_validate(dict(
                id=row[0], round_id=row[1], player_id=row[2], prompt=row[3],
                image_path=row[4], is_original=bool(row[5]),
                originality_score=row[6], submitted_at=row[7],
            ))
            submissions.append(obj.map())

        # Return the list.
        return submissions
