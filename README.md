# Alien Invasion

A 2D space shooter built with Python and Pygame. Move your ship, fire at the fleet of aliens, and stop them before they reach the bottom of the screen.

## Features

- Fullscreen gameplay
- Ship that moves left and right
- Limited number of bullets on screen at a time
- Fleet of aliens that moves sideways and drops down at the screen edges
- Collision detection between bullets, aliens and your ship
- Lives system, with a new fleet when you clear the screen

## Controls

- **Left / Right arrow:** move the ship
- **Space:** fire a bullet
- **Q:** quit the game

## Requirements

- Python 3.x
- Pygame

Install Pygame with `pip install pygame`.

## Running the Game

Run the main file from the project folder, for example `python alien_invasion.py`.

## Project Structure

- `alien_invasion.py`: main game class and game loop
- `settings.py`: game settings
- `game_stats.py`: tracks lives and game state
- `ship.py`: the player's ship
- `bullet.py`: the bullets the ship fires
- `alien.py`: the alien enemies

## Concepts Practised

- Object-oriented programming with classes
- Game loops and event handling
- Sprites and sprite groups in Pygame
- Collision detection

## License

This project is open source and available under the MIT License.
