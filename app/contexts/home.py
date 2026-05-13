'''Prompt Mayhem – Home View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: home_view
class HomeView(ViewContext):
    '''
    Home page – create a new game session.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize home state.'''

        # Set default values.
        self.session.set('session_id', None)
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the home page UI.'''

        # Page title.
        st.title('🎨 Prompt Mayhem')
        st.markdown('*Chaotic AI image prompt party game*')

        st.divider()

        # Create game button.
        if st.button('🎮 Create New Game', use_container_width=True):
            try:
                session_id = self.dispatch('game.create')
                self.session.set('session_id', session_id)
                st.session_state['game_session_id'] = session_id
                self.session.set('error', None)
                st.rerun()
            except TiferetError as e:
                self.session.set('error', str(e))

        # Show session ID if created.
        session_id = self.session.get('session_id')
        if session_id:
            st.success(f'Game created! Session: `{session_id[:8]}...`')
            st.info('Head to the **Lobby** page to add players.')

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
