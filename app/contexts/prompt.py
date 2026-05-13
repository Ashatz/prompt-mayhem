'''Prompt Mayhem – Prompt Turn View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: prompt_turn_view
class PromptTurnView(ViewContext):
    '''
    Prompt turn page – current player enters their prompt.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize prompt turn state.'''

        # Set default values.
        self.session.set('submission_id', None)
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the prompt turn UI.'''

        # Page title.
        st.title('✏️ Your Turn!')

        # Get context from session state.
        theme = st.session_state.get('current_theme', '')
        round_id = st.session_state.get('current_round_id', '')
        player_id = st.session_state.get('current_player_id', '')

        # Show the theme reminder.
        st.info(f'🎯 Theme: **{theme}**')

        # Prompt input.
        prompt = st.text_area(
            'Enter your prompt:',
            placeholder='Describe something wild related to the theme...',
            max_chars=500,
            key=f'{self.key}_prompt',
        )

        # Submit button.
        if st.button('🚀 Submit Prompt', use_container_width=True):
            if prompt and prompt.strip():
                try:
                    # Moderate first.
                    self.dispatch('image.moderate', prompt=prompt)

                    # Submit the prompt.
                    submission_id = self.dispatch(
                        'prompt.submit',
                        round_id=round_id,
                        player_id=player_id,
                        prompt=prompt,
                    )

                    # Detect originality.
                    self.dispatch(
                        'prompt.detect_originality',
                        round_id=round_id,
                        submission_id=submission_id,
                    )

                    self.session.set('submission_id', submission_id)
                    self.session.set('error', None)
                    st.success('Prompt submitted!')

                except TiferetError as e:
                    self.session.set('error', str(e))
            else:
                st.warning('Please enter a prompt!')

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
