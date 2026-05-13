'''Prompt Mayhem – Theme Reveal View Context'''

# *** imports

# ** infra
import streamlit as st

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: theme_reveal_view
class ThemeRevealView(ViewContext):
    '''
    Theme reveal page – display the wild theme with dramatic effect.
    '''

    # * method: render
    def render(self):
        '''Render the theme reveal UI.'''

        # Get theme from session state.
        theme = st.session_state.get('current_theme', 'Mystery Theme')

        # Big dramatic reveal.
        st.markdown('---')
        st.markdown(
            f'<h1 style="text-align: center; font-size: 3em;">🎯</h1>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<h2 style="text-align: center;">Your Theme Is...</h2>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<h1 style="text-align: center; color: #FF6B6B; font-size: 2.5em;">'
            f'{theme}</h1>',
            unsafe_allow_html=True,
        )
        st.markdown('---')

        # Transition button.
        if st.button('✏️ Start Prompting!', use_container_width=True):
            st.rerun()
