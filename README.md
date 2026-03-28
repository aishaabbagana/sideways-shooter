# Sideways Shooter

A simple shooting game built with Python and Pygame. You control a ship on the left side of the screen and shoot at trash moving towards you from the right. The game gets faster each level.

This is an exercise from the Alien Invasion project in *Python Crash Course* by Eric Matthes (Chapter 14). The main project is a vertical shooter — this exercise flips it sideways, adding a trash theme and sound effects.

🎮 [Watch gameplay demo](videos/short_gameplay.mp4) | [Extended gameplay](videos/long_gameplay.mp4)

## How to Play

- Move the **ship** up and down with the arrow keys
- Press **Space** to shoot (up to 5 bullets at a time)
- **Trash** moves from right to left — if it reaches your side, you lose a life
- Clear all the trash to move to the next level (things speed up each time)
- You get **3 lives** per game
- The game tracks your **score** and **high score**

## What's in the Project

- Each part of the game (ship, bullets, trash, scoreboard, etc.) has its own file
- Bullets and trash use collision detection so the game knows when something's been hit
- The game speeds up each level and the points go up too
- Sound effects for shooting and explosions
- A Play button to start or restart

## Project Structure

```
sideways-shooter/
├── sideways_shooter.py    # Main game file
├── settings.py            # Game settings (speed, screen size, etc.)
├── ship.py                # The player's ship
├── bullet.py              # Bullets
├── trash.py               # Trash (the enemies)
├── button.py              # Play button
├── game_stats.py          # Tracks score, lives, level
├── scoreboard.py          # Displays score and lives on screen
├── sound_effects.py       # Loads the sound effects
├── images/
│   ├── ship.bmp
│   └── trash.png
└── sounds/
    ├── laser1.wav
    └── Explosion_02.wav
```

## Controls

| Key | Action |
|-----|--------|
| ↑ | Move ship up |
| ↓ | Move ship down |
| Space | Shoot |
| Q | Quit |
| Mouse click | Start game |

## How to Run

You'll need Python 3.12 or lower — Pygame doesn't support 3.13+ yet.

```bash
pip install pygame
python sideways_shooter.py
```

If you have multiple Python versions:
```bash
py -3.12 -m pip install pygame
py -3.12 sideways_shooter.py
```

## What I Learned

- Using classes in Python to organise code into separate files
- Working with Pygame (drawing to the screen, detecting collisions, playing sounds, handling keyboard input)
- How a game loop works — checking for input, updating the game, then redrawing the screen
- Making the game get harder over time by changing speed and point values

## Built With

- Python
- Pygame

## Credit

Exercise from the Alien Invasion section of [Python Crash Course](https://nostarch.com/python-crash-course-3rd-edition) by Eric Matthes. 