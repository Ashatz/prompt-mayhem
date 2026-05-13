'''Prompt Mayhem – Gallery View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: gallery_view
class GalleryView(ViewContext):
    '''
    Gallery page – generate and reveal AI images.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize gallery state.'''

        # Set default values.
        self.session.set('images_generated', False)
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the gallery UI.'''

        # Page title.
        st.title('🖼️ Gallery')

        # Get context.
        session_id = st.session_state.get('home_session_id', '')

        st.markdown('AI-generated images will appear here after generation.')
        st.info('In a full game, images generate automatically and reveal one by one.')

        # Placeholder for image display.
        st.markdown('---')
        st.markdown(
            '<p style="text-align: center; color: #888; font-size: 1.5em;">'
            '🎨 Images will appear here...</p>',
            unsafe_allow_html=True,
        )

        # Transition to voting.
        if st.button('🗳️ Proceed to Voting', use_container_width=True):
            st.rerun()

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
