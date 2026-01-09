# 'Fall Down' (Python & Pygame)

This is my first ever game, developed in one week using Python and Pygame

<br>

## 🎮 | How it works
- Use '**A**' and '**D**' or the **Arrow-Keys** to move
- Don't get hit by the falling obstacles, otherwise the game is over!

<br>

## 🖼️ | Preview

![Gameplay Demo](graphics/github-preview-files/falldown-preview.gif)
![screenshot](graphics/github-preview-files/falldown-screen-preview.png)

<br>

## 🧠 | Concepts used
- Mixed programming approach – combining object-oriented programming (OOP) with procedural code
- Start-screen / end-screen
- Constant movement regardless the frame-rate using delta time
- Player movement animations

<br>

## 📁 | Project Structure
- `graphics/` - Contains all the graphics (Obstacle images, player images for animation, Both the screens) and the font
- `screens/` - Python files that manage the logic of the start-screen and the end-screen
- `sprites/` - Includes the logic for the main objects in the game: Player and Obstacle
- `game_setup.py` - Main game logic and main()-method
- `requirements.txt` - Python dependencies
- `settings.py` - fundamental preferences for the game (e.g. Screen dimensions, FPS ...)
- `start.py` - Initializing file

<br>

## 👨‍⚖️ | Credits

### 1. D-DIN Font
- Copyright © 2017 Datto Inc.
- Licensed under the [SIL Open Font License, Version 1.1](http://scripts.sil.org/OFL).
- Font available at: https://www.datto.com/fonts/d-din
- Reserved Font Names: "D-DIN", "D-DIN Condensed", "D-DIN Expanded"

### 2. Concepts
- The concepts *player animation* and *constant movement* were inspired by online tutorials and adapted to fit this project
- Source: ["Clear Code"](https://youtube.com/@clearcode?si=yKE8NOR3b9ll5r0C) on YouTube

### 3. Other
- The GIF was made using [ezgif](https://ezgif.com/maker)

<br>

## 🚀 | Installation

1. Clone the repository
```
git clone https://github.com/nickw07/falldown-pygame.git
cd falldown-pygame
```

2. Recommended: Create a virtual environment and activate it *(Example shows activation in CMD)*
```
python -m venv .venv
```
```
.venv\Scripts\activate.bat
```

3. Install required packages
```
pip install -r requirements.txt
```

4. Run the application (`start.py` in the project folder)
```
python start.py
```

<br>

## 📒 | Notes
- The application was developed using Python 3.12 and PyCharm
- The graphics are self-made except for the font (source above)

<br>

## 🐛 | Bugs
- Feel free to report any bugs