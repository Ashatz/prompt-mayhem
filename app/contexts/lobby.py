'''Prompt Mayhem – Lobby View Context'''

# *** imports

# ** infra
import streamlit as st
from tiferet import TiferetError

# ** app
from tiferet_streamlit import ViewContext

# *** contexts

# ** context: lobby_view
class LobbyView(ViewContext):
    '''
    Lobby page – join game as saved or guest player, view player list, start game.
    '''

    # * method: init_state
    def init_state(self):
        '''Initialize lobby state.'''

        # Set default values.
        self.session.set('players', [])
        self.session.set('error', None)

    # * method: render
    def render(self):
        '''Render the lobby page UI.'''

        # Page title.
        st.title('🏠 Game Lobby')

        # Get session ID from global session state.
        session_id = st.session_state.get('game_session_id')
        if not session_id:
            st.warning('No game session found. Go to **Home** to create one.')
            return

        st.caption(f'Session: `{session_id[:8]}...`')
        st.divider()

        # Join options.
        col1, col2 = st.columns(2)

        with col1:
            st.subheader('Saved Player')
            name = st.text_input('Display Name', key=f'{self.key}_name')
            if st.button('Register & Join'):
                if not name or not name.strip():
                    self.session.set('error', 'Please enter a display name.')
                else:
                    try:
                        player_id = self.dispatch('player.register', display_name=name.strip())
                        self.dispatch('player.join', session_id=session_id, player_id=player_id)
                        self.session.set('error', None)
                        st.rerun()
                    except TiferetError as e:
                        self.session.set('error', str(e))

        with col2:
            st.subheader('Guest Player')
            if st.button('🎲 Random Name & Join'):
                try:
                    guest_name = self.dispatch('player.guest_name')
                    player_id = self.dispatch('player.register', display_name=guest_name)
                    self.dispatch('player.join', session_id=session_id, player_id=player_id)
                    st.rerun()
                except TiferetError as e:
                    self.session.set('error', str(e))

        st.divider()

        # Player list – refresh from DB on every render.
        st.subheader('Players')
        try:
            players = self.dispatch('lobby.get_players', session_id=session_id)
            if players:
                for i, player in enumerate(players):
                    badge = '👤' if not player.is_guest else '🎭'
                    st.markdown(f'{badge} **{player.display_name}**')
                st.caption(f'{len(players)} player(s) in lobby')
            else:
                st.info('No players yet. Join above!')
        except TiferetError:
            st.info('No players yet. Join above!')

        st.divider()

        # Start game button.
        if st.button('🚀 Start Game', use_container_width=True):
            try:
                result = self.dispatch('game.start_round', session_id=session_id)
                st.session_state['current_round_id'] = result['round_id']
                st.session_state['current_theme'] = result['theme']
                st.rerun()
            except TiferetError as e:
                self.session.set('error', str(e))

        # Show error if any.
        error = self.session.get('error')
        if error:
            st.error(f'Error: {error}')
