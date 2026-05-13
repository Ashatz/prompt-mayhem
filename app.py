'''Prompt Mayhem – Streamlit Entry Point'''

from tiferet_streamlit import StreamlitApp

from app.contexts.home import HomeView
from app.contexts.lobby import LobbyView
from app.contexts.theme import ThemeRevealView
from app.contexts.prompt import PromptTurnView
from app.contexts.gallery import GalleryView
from app.contexts.voting import VotingView
from app.contexts.scoreboard import ScoreboardView

StreamlitApp('prompt_mayhem', pages={
    'home': HomeView,
    'lobby': LobbyView,
    'theme': ThemeRevealView,
    'prompt': PromptTurnView,
    'gallery': GalleryView,
    'voting': VotingView,
    'scoreboard': ScoreboardView,
}, app_yaml_file='config.yml')
