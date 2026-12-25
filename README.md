# Flappy Ghost

A Flappy Bird-style game built with Python and Pygame. Guide a ghost through a series of pipes by tapping any key to flap upward, with gravity constantly pulling it back down.

## Project in Action

Here is a demo video!

https://github.com/user-attachments/assets/6ccd0c68-2047-42d8-89fa-55448919d5d8

## Features

- Physics-based flight: gravity pulls the ghost down, any keypress gives it an upward boost
- Two independently spawning pipe pairs with randomized gap positions
- Score increases each time a pipe pair passes off screen
- Collision detection ends the run and shows a game over screen
- Restart with the Enter key or by clicking the Restart button

## Requirements

- Python 3
- Pygame

Install Pygame with:

```bash
pip install pygame
```

## Files

| File | Purpose |
|---|---|
| `main.py` | Main game loop, physics, collision, and rendering |
| `config.py` | Tunable constants for gravity, starting velocity, and pipe speed |
| `images/` | Ghost sprite, pipes, background, and game over graphics |
| `build.sh` | Builds the browser version into `dist/` with pygbag |
| `wrangler.jsonc` | Cloudflare Workers config that serves `dist/` as static assets |

## Usage

Run the game from the project folder:

```bash
python main.py
```

## Deploying to Cloudflare

The game runs in the browser via [pygbag](https://pygame-web.github.io/), which compiles it to WebAssembly. The output is a static site that Cloudflare Workers serves from `dist/`.

Build and deploy from your machine:

```bash
./build.sh
npx wrangler deploy
```

Or connect the GitHub repo in the Cloudflare dashboard (Workers & Pages → Create → Import a repository) and set:

| Setting | Value |
|---|---|
| Build command | `./build.sh` |
| Deploy command | `npx wrangler deploy` |

To test locally, run `npx wrangler dev` after building and open `http://127.0.0.1:8787`. Use `127.0.0.1` rather than `localhost`: pygbag's runtime switches to a local dev package server on `localhost` URLs, and the game won't load.

## Controls

| Input | Action |
|---|---|
| Any key | Flap upward |
| Enter | Restart after losing |
| Left click on Restart button | Restart after losing |

## Configuration

Gameplay feel can be adjusted in `config.py`:

| Setting | Description |
|---|---|
| `ACCELERATION` | How quickly gravity affects the ghost's vertical speed |
| `START_VELOCITY` | Upward speed applied on each flap |
| `PIPE_SPEED` | How fast pipes move across the screen |

## License

MIT