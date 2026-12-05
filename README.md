# santa-drops

## Demo
Demo Video: https://youtu.be/2T3IomqKCV0?si=cc8n8mtgmWNwzmyw

## GitHub Repository
GitHub Repo: https://github.com/0919x1219-svg/santa-drops

## Description
Santa's Drop is a Christmas arcade game I made with Python and pygame. Santa flies over a snowy town at night, dodges obstacles, and drops presents onto houses and chimneys. The catch is that the number of presents is limited in every level, so I can't just spam the space bar. Dropping a present into a chimney gives 3 points and landing on a house gives 1 point. To clear a level, the player has to reach the goal score before running out of presents.

The game has 3 levels. Each level has fewer presents, faster obstacles, and more kinds of obstacles. Level 1 only has birds, level 2 adds planes, and level 3 adds power lines. The player has 3 lives, and after getting hit, Santa blinks for about a second and can't be hit again for a bit. The game ends with GAME OVER if the lives run out, NO PRESENTS if the player runs out of presents without reaching the goal, and YOU WIN if all 3 levels are cleared.

I'm studying animation and game art, so I wanted the game to look like a pixel art Christmas card. All the visuals (Santa's sleigh, houses, snow, birds, planes, hearts) are drawn with code using pygame shapes, and the sound effects are also generated in code, so there are no image or sound effect files in the project.

## How to Run
1. Install the library: `pip install -r requirements.txt`
2. Run the game: `python src/project.py`

Controls:
- Up / Down arrows: move Santa
- Space bar: drop a present
- Mouse: click the menu buttons
- ESC: go back to the main menu

## Files
- `src/project.py`: the whole game. It has the `main` function with the game loop and the helper functions for drawing, moving Santa, spawning obstacles, dropping presents, collision checks, scoring, sound effects, and the menu screens.
- `requirements.txt`: the library needed to run the game (pygame-ce).
- `assets/fonts/`: the pixel font used for all text.
- `assets/music/`: the Christmas music tracks that play in a loop.
- `proposal.md`: my project proposal from earlier in the course.

## Design Considerations
- **Game states:** The game uses a `state` variable (menu, how to play, play, level clear, game over, win) so one game loop can show different screens.
- **Level settings in one table:** The number of presents, goal score, obstacle speed, spawn rate, and obstacle types for each level are stored in a `LEVELS` list at the top of the file, so it is easy to change the difficulty.
- **Scrolling background:** The background is drawn once and scrolled by drawing two copies side by side. Because the house spacing divides the screen width evenly, the loop looks seamless. The same math is used to find where the chimneys and houses are on screen, so presents can collide with them.
- **No asset files for visuals and sound effects:** I drew everything with shapes and generated the sound effects with code, which kept the project small and avoided copyright problems.
- **Fairness:** Getting hit gives temporary invincibility so one obstacle can't take all 3 lives at once.

## Future Improvements
- Replace the shape drawings with hand-drawn pixel art sprites and animations
- Add a high score that is saved between sessions
- Add more levels and obstacles that move up and down
- Add a pause menu and a volume setting
- Add a Credits screen inside the game

## References & Credits

### Tutorials & Documentation
- **Infinite Horizontal Scrolling (`draw_background`):** Coding With Russ - *PyGame Beginner Tutorial in Python - Infinite Scrolling Background* (https://www.youtube.com/watch?v=ARt6DLP38-Y)
  - Referenced the dual-blit surface wrapping technique to continuously scroll the procedural night sky and houses horizontally.
- **Menu State & Interactive Buttons (`make_buttons`, `draw_menu`):** Coding With Russ - *How to Create a Menu in Pygame* (https://www.youtube.com/watch?v=2iyx8_elcYg)
  - Adapted the string-based game state switching (`menu`, `howto`, `play`) and `pygame.Rect.collidepoint()` logic for button hover effects and click detection.
- **Snowfall Particle Effect (`make_snow`, `update_snow`):** ProgrammingKnowledge - *How to Create Snow Fall Animation in Python using PyGame* (https://www.youtube.com/watch?v=QPyXbyAy0SM)
  - Referenced the coordinate list loop to animate falling snowflakes with randomized speeds and screen-wrap resets.
  - **Collision Detection (`check_hit`, `check_present_hits`, `get_targets`):** Coding With Russ - *Collisions in Pygame - Beginner Tutorial* (https://www.youtube.com/watch?v=BHr9jxKithk)
  - Referenced `pygame.Rect.colliderect()` for obstacle hit detection and matching dropped presents against scrolling chimney and house hitboxes.
- **Particle Burst Effects (`spawn_burst`, `update_effects`, `draw_effects`):** DaFluffyPotato - *Particles - Pygame Tutorial* (https://www.youtube.com/watch?v=F69-t33e8tk)
  - Adapted the list-based particle loop with randomized velocity, gravity, and shrinking lifetime for chimney and house hit bursts.
- **Gravity & Falling Physics (`drop_present`, `update_presents`):** John Elder - *Add Gravity To Our Platformer Game - PyGame Thursdays 27* (https://www.youtube.com/watch?v=mF29gtB0foI)
  - Referenced vertical velocity acceleration (`GRAVITY`) to simulate falling presents dropped from Santa's sleigh.
- **Game Over & Level Reset Flow (`draw_end_screen`, `main`):** Kenny Yip Coding - *Pygame Tutorial 25 - Game Over and Reset Game* (https://www.youtube.com/watch?v=kmO5UAb6Vgw)
  - Referenced for transitioning to end screens when lives or presents run out and resetting game state variables on restart.
- **Procedural Chiptune SFX (`make_sound`, `make_sounds`):** FünFET - *How to make a Simple Sound Synthesizer in Python* (https://www.youtube.com/watch?v=ITk2QMjCMao)
  - Referenced square-wave digital audio synthesis concepts to generate retro sound effects in code using Python's `array` module and `pygame.mixer.Sound`.
- **Custom Typography (`load_font`, `draw_text`):** *Pygame Font Rendering Tutorial* (https://www.youtube.com/watch?v=tK-r89FYF-M)
  - Used to load the external `.ttf` font file with fallback handling and render drop-shadow UI text.
- **Playlist Auto-Advance & Transparent Overlay (`MUSIC_END`, `draw_panel`):** Pygame Official Documentation (`pygame.mixer.music.set_endevent` & `pygame.Surface` `SRCALPHA`)
  - Referenced for queuing multiple background tracks using custom end-events and rendering the semi-transparent overlay panel on the instructions screen.

### Assets & Visuals
- **Graphics & Sprites:** All visuals (gradient sky, moon, snow-covered houses, chimneys, snowflakes, and Santa's sleigh) were procedurally drawn in Python using `pygame.draw` primitives.
**Sound Effects (SFX):** All retro sound effects (present drop, house/chimney hit, damage, level clear, game over) were procedurally synthesized in code using square-wave buffers via Python's `array` module and `pygame.mixer.Sound`.
- **Font:** *Press Start 2P* (`PressStart2P-Regular.ttf`) designed by CodeMan38, sourced from Google Fonts.
- **Background Music:** *Christmas Eve by Aylex (https://freetouse.com/music/aylex/christmas-eve), Christmas in the Air by Aylex (https://freetouse.com/music/aylex/christmas-in-the-air), Greetings by Aetheric (https://freetouse.com/music/aetheric/greetings), Winter Magic by Moavii (https://freetouse.com/music/moavii/winter-magic)*

 