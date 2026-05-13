**✅ Updated Conceptual Design: Prompt Mayhem – Phase 1 MVP (with AI Integration)**

### 1. Overview
**Phase 1 MVP** is a **local-first, single-machine party experience** built with **Tiferet + tiferet-streamlit**.  

Players gather around one computer (or multiple browser tabs), take **turns** submitting prompts under time pressure, generate AI images, vote anonymously, and chase **Originality Bonuses**.  

Everything runs locally with **SQLite** as the temporary backend — a natural stepping stone before PostgreSQL in the real-time Phase 2.

### 2. Core Gameplay Loop (Phase 1 – Turn-Based)
1. Host starts a local game session.
2. Players join as **Saved User** or **Guest** (auto random name generator).
3. Wild theme revealed.
4. **Timed turns**: One player at a time gets 20–30 seconds to enter a prompt.
5. After all submissions → AI image generation (queued).
6. Anonymous gallery reveal.
7. Anonymous voting.
8. Scoreboard with originality + speed bonuses.
9. Repeat or end session.

This turn-based approach on a shared screen creates excellent party energy (trash talk, cheering, pressure).

### 3. AI Model Integration (OpenAI – Current Best Practice)

#### Recommended Model (2026)
- Primary: **`gpt-image-1.5`** (successor to DALL·E 3)
- Fallback: `dall-e-2` or `dall-e-3` (if still available via API)
- Why: Better quality, prompt understanding, and safety filters.

#### Implementation in Tiferet
- **Utility**: `tiferet/utils/ai/image_generator.py` → `ImageGenerationService`
- **Domain Event**: `GenerateImage` (or `GenerateImagesBatch`)
- Uses official `openai` Python SDK (async where possible).

**Key Patterns**:
- Async queue (even locally) so Streamlit doesn't freeze during generation.
- Progress indicators in Streamlit UI (“Generating image 3 of 6…”).
- Automatic prompt moderation via OpenAI Moderation API before generation.
- Images saved to local folder + Cloudflare R2-ready path structure for Phase 2.
- Configurable via `app/configs/game.yml` (model, size, quality, number of images, etc.).

**Example Domain Event Snippet** (conceptual):
```python
# * method: execute
@DomainEvent.parameters_required(['prompt', 'player_id'])
async def execute(self, prompt: str, player_id: str, **kwargs):
    # Moderate prompt first
    await self.moderation_service.check(prompt)
    
    # Generate
    result = await self.image_service.generate(
        prompt=prompt,
        model="gpt-image-1.5",
        size="1024x1024",
        quality="standard"
    )
    
    # Save + return URL/path
    return self.submission_repo.save_image(player_id, result.url)
```

### 4. Data Layer – SQLite (Phase 1) → PostgreSQL (Phase 2)

**Perfect stepping stone**:
- **Phase 1**: `SqliteService` + `GameSqliteRepository` (already in Tiferet utils/repos)
- Stores: Players (saved profiles), GameSessions, Rounds, Submissions, Votes, Scores
- Local file: `app/data/prompt_mayhem.db`
- Easy migration path (same SQL, just swap repo implementation)

**Saved Users** get persistent records (total score, games played, favorite themes, etc.) — seeds future gacha/merch unlocks.

**Guests** are session-only.

### 5. Streamlit UI Flow (tiferet-streamlit)
- Single SPA with clean state transitions via `ViewContext`.
- Views:
  - Home / Create Game
  - Lobby (join as Saved / Guest + random name button)
  - Theme Reveal + Timer
  - **Prompt Turn** (only current player sees input box + big countdown)
  - Gallery (images appear one by one with progress)
  - Voting
  - Scoreboard (highlight originality bonuses)

Real-time feel simulated via timers + `st.rerun()` + session state.

### 6. Acceptance Criteria for Phase 1
1. Full local game session playable with 4–8 players on one machine (multiple tabs).
2. OpenAI image generation works reliably with progress feedback.
3. SQLite persistence for saved users (scores carry over between sessions).
4. Random name generator + Saved vs Guest flow.
5. Originality detection (exact + fuzzy) + visible bonuses.
6. All logic in clean Tiferet Domain Events + Services.
7. Easy config for AI model parameters.

### 7. Non-Functional
- **Local only** — `streamlit run app.py`
- **Cost control** — Optional daily limit / manual API key entry.
- **Safety** — Moderation on every prompt.
- **Extensibility** — Swap SQLite → Postgres repo with almost zero code change when moving to real-time.

---

This design keeps **Phase 1** simple, fun, and fully playable at a real party tonight, while setting up a clean path to the full real-time version with PostgreSQL + WebSockets.

Would you like me to:
1. Draft the **full TRD** for Phase 1 MVP (including AI integration details)?
2. Start defining the key Domain Objects and Domain Events?
3. Sketch the `tiferet-streamlit` ViewContext structure?

Let me know the next step!