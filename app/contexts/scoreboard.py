'''Prompt Mayhem – Scoreboard View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: scoreboard_view
class ScoreboardView(ViewContext):
    '''
    Scoreboard page – display ranked scores with originality bonuses.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize scoreboard state.'''

        # Set default values.
        self.session.set('scores', [])
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the scoreboard UI.'''

        # Page title.
        st.title('🏆 Scoreboard')

        # Get context.
        round_id = st.session_state.get('current_round_id', '')
        session_id = st.session_state.get('home_session_id', '')

        # Calculate scores button.
        if st.button('📊 Calculate Scores', use_container_width=True):
            try:
                scores = self.dispatch(
                    'vote.scores',
                    round_id=round_id,
                    session_id=session_id,
                )
                self.session.set('scores', scores)
                self.session.set('error', None)
            except TiferetError as e:
                self.session.set('error', str(e))

        st.divider()

        # Display scores.
        scores = self.session.get('scores')
        if scores:
            for i, entry in enumerate(scores):
                medal = ['🥇', '🥈', '🥉'][i] if i < 3 else f'#{i+1}'
                col1, col2, col3 = st.columns([1, 3, 2])
                with col1:
                    st.markdown(f'### {medal}')
                with col2:
                    st.markdown(f'**{entry.display_name}**')
                with col3:
                    bonus_text = ''
                    if entry.originality_bonus > 0:
                        bonus_text = f' ✨+{entry.originality_bonus:.1f}'
                    st.markdown(f'**{entry.total:.1f}** pts{bonus_text}')
        else:
            st.info('Scores will appear here after calculation.')

        st.divider()

        # Game controls.
        col1, col2 = st.columns(2)
        with col1:
            if st.button('🔄 Next Round', use_container_width=True):
                st.rerun()
        with col2:
            if st.button('🏁 End Game', use_container_width=True):
                try:
                    self.dispatch('game.end', session_id=session_id)
                    st.success('Game over! Thanks for playing!')
                except TiferetError as e:
                    self.session.set('error', str(e))

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
