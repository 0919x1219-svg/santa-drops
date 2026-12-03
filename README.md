# santa-drops

## References & Credits

### Tutorials & Documentation
- **Infinite Horizontal Scrolling (`draw_background`):** Coding With Russ - *PyGame Beginner Tutorial in Python - Infinite Scrolling Background* (https://www.youtube.com/watch?v=ARt6DLP38-Y)
  - Referenced the dual-blit surface wrapping technique to continuously scroll the procedural night sky and houses horizontally.
- **Menu State & Interactive Buttons (`make_buttons`, `draw_menu`):** Coding With Russ - *How to Create a Menu in Pygame* (https://www.youtube.com/watch?v=2iyx8_elcYg)
  - Adapted the string-based game state switching (`menu`, `howto`, `play`) and `pygame.Rect.collidepoint()` logic for button hover effects and click detection.
- **Snowfall Particle Effect (`make_snow`, `update_snow`):** ProgrammingKnowledge - *How to Create Snow Fall Animation in Python using PyGame* (https://www.youtube.com/watch?v=QPyXbyAy0SM)
  - Referenced the coordinate list loop to animate falling snowflakes with randomized speeds and screen-wrap resets.
- **Custom Typography (`load_font`, `draw_text`):** *Pygame Font Rendering Tutorial* (https://www.youtube.com/watch?v=tK-r89FYF-M)
  - Used to load the external `.ttf` font file with fallback handling and render drop-shadow UI text.
- **Playlist Auto-Advance & Transparent Overlay (`MUSIC_END`, `draw_panel`):** Pygame Official Documentation (`pygame.mixer.music.set_endevent` & `pygame.Surface` `SRCALPHA`)
  - Referenced for queuing multiple background tracks using custom end-events and rendering the semi-transparent overlay panel on the instructions screen.

### Assets & Visuals
- **Graphics & Sprites:** All visuals (gradient sky, moon, snow-covered houses, chimneys, snowflakes, and Santa's sleigh) were procedurally drawn in Python using `pygame.draw` primitives.
- **Font:** *Press Start 2P* (`PressStart2P-Regular.ttf`) designed by CodeMan38, sourced from Google Fonts.
- **Background Music:** *Christmas Eve by Aylex (https://freetouse.com/music/aylex/christmas-eve), Christmas in the Air by Aylex (https://freetouse.com/music/aylex/christmas-in-the-air), Greetings by Aetheric (https://freetouse.com/music/aetheric/greetings), Winter Magic by Moavii (https://freetouse.com/music/moavii/winter-magic)*

 