'''Prompt Mayhem – Vote Domain Events'''

# *** imports

# ** core
import uuid
from typing import List
from collections import Counter

# ** infra
from tiferet.events.settings import DomainEvent

# ** app
from ..domain.vote import Vote, ScoreEntry
from ..interfaces.vote import VoteService
from ..interfaces.submission import SubmissionService
from ..interfaces.game import GameService
from .settings import SELF_VOTE_NOT_ALLOWED_ID, ALREADY_VOTED_ID

# *** events

# ** event: cast_vote
class CastVote(DomainEvent):
    '''
    Event to cast a vote for a submission.
    '''

    # * attribute: vote_service
    vote_service: VoteService

    # * attribute: submission_service
    submission_service: SubmissionService

    # * init
    def __init__(self, vote_service: VoteService, submission_service: SubmissionService):
        '''
        Initialize the CastVote event.

        :param vote_service: The vote service.
        :type vote_service: VoteService
        :param submission_service: The submission service.
        :type submission_service: SubmissionService
        '''

        # Set dependencies.
        self.vote_service = vote_service
        self.submission_service = submission_service

    # * method: execute
    @DomainEvent.parameters_required(['round_id', 'voter_id', 'submission_id'])
    def execute(self,
            round_id: str,
            voter_id: str,
            submission_id: str,
            **kwargs,
        ) -> str:
        '''
        Cast a vote for a submission.

        :param round_id: The round identifier.
        :type round_id: str
        :param voter_id: The voter player identifier.
        :type voter_id: str
        :param submission_id: The submission to vote for.
        :type submission_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: The vote identifier.
        :rtype: str
        '''

        # Verify the voter hasn't already voted.
        self.verify(
            expression=not self.vote_service.has_voted(round_id, voter_id),
            error_code=ALREADY_VOTED_ID,
            round_id=round_id,
            voter_id=voter_id,
        )

        # Verify no self-voting.
        submission = self.submission_service.get(submission_id)
        self.verify(
            expression=submission.player_id != voter_id,
            error_code=SELF_VOTE_NOT_ALLOWED_ID,
            voter_id=voter_id,
            submission_id=submission_id,
        )

        # Create and save the vote.
        vote_id = str(uuid.uuid4())
        vote = Vote(
            id=vote_id,
            round_id=round_id,
            voter_id=voter_id,
            submission_id=submission_id,
        )
        self.vote_service.save(vote)

        # Return the vote ID.
        return vote_id


# ** event: calculate_scores
class CalculateScores(DomainEvent):
    '''
    Event to calculate scores for a round.
    '''

    # * attribute: vote_service
    vote_service: VoteService

    # * attribute: submission_service
    submission_service: SubmissionService

    # * attribute: game_service
    game_service: GameService

    # * init
    def __init__(self,
            vote_service: VoteService,
            submission_service: SubmissionService,
            game_service: GameService,
        ):
        '''
        Initialize the CalculateScores event.

        :param vote_service: The vote service.
        :type vote_service: VoteService
        :param submission_service: The submission service.
        :type submission_service: SubmissionService
        :param game_service: The game service.
        :type game_service: GameService
        '''

        # Set dependencies.
        self.vote_service = vote_service
        self.submission_service = submission_service
        self.game_service = game_service

    # * method: execute
    @DomainEvent.parameters_required(['round_id', 'session_id'])
    def execute(self,
            round_id: str,
            session_id: str,
            **kwargs,
        ) -> List[ScoreEntry]:
        '''
        Calculate scores for a round.

        :param round_id: The round identifier.
        :type round_id: str
        :param session_id: The session identifier.
        :type session_id: str
        :param kwargs: Additional keyword arguments.
        :type kwargs: dict
        :return: Ranked list of score entries.
        :rtype: List[ScoreEntry]
        '''

        # Get votes, submissions, and players.
        votes = self.vote_service.get_by_round(round_id)
        submissions = self.submission_service.get_by_round(round_id)
        players = self.game_service.get_session_players(session_id)

        # Build player name lookup.
        player_names = {p.id: p.display_name for p in players}

        # Count votes per submission.
        vote_counts = Counter(v.submission_id for v in votes)

        # Build submission lookup.
        sub_by_player = {s.player_id: s for s in submissions}

        # Calculate scores.
        entries = []
        for player in players:
            sub = sub_by_player.get(player.id)
            vote_count = 0
            originality_bonus = 0.0

            if sub:
                vote_count = vote_counts.get(sub.id, 0)
                originality_bonus = sub.originality_score * 2.0 if sub.is_original else 0.0

            total = float(vote_count) + originality_bonus

            entry = ScoreEntry(
                player_id=player.id,
                display_name=player_names.get(player.id, 'Unknown'),
                votes=vote_count,
                originality_bonus=originality_bonus,
                speed_bonus=0.0,
                total=total,
            )
            entries.append(entry)

        # Sort by total score descending.
        entries.sort(key=lambda e: e.total, reverse=True)

        # Return the ranked entries.
        return entries
