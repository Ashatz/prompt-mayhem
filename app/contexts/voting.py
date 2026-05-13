'''Prompt Mayhem – Voting View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: voting_view
class VotingView(ViewContext):
    '''
    Voting page – players vote for their favorite submission.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize voting state.'''

        # Set default values.
        self.session.set('voted', False)
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the voting UI.'''

        # Page title.
        st.title('🗳️ Vote!')
        st.markdown('Pick your favorite image (you cannot vote for your own).')

        # Get context.
        round_id = st.session_state.get('current_round_id', '')
        voter_id = st.session_state.get('current_player_id', '')

        st.divider()

        # Placeholder voting interface.
        st.info('Images would be displayed in a grid here for voting.')
        st.markdown(
            '<p style="text-align: center; color: #888; font-size: 1.5em;">'
            '🖼️ Vote for your favorite!</p>',
            unsafe_allow_html=True,
        )

        # Transition to scoreboard.
        if st.button('📊 View Scores', use_container_width=True):
            st.rerun()

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
