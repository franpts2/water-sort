# Water Sort AI

This project is a Water Sort puzzle game where different AI search algorithms can be used to find the solution.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

Make sure you have Python 3 installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

You will also need `pip` for installing packages.

### Installation

1.  Unzip the project folder.
2.  Navigate to the project directory:
    ```sh
    cd IA_2526
    ```
3.  Install the required packages (see below).

## Needed Packages

This project requires the following Python package:

*   `pygame-ce`: For the game's graphical user interface.

You can install it using pip:
```sh
pip install pygame-ce
```

## How to Run

To run the game, execute the `main.py` script from the `src` directory:

```sh
python src/main.py
```

## How to Play

- Use the mouse to select the tubes.
- Click on the tube you want to move water from, and then click on the tube you want to move water to.
- The goal is to have each tube contain only one color.
- You can see hints and select different AI algorithms to solve the puzzle for you.

## Project Structure

```
├── data/
│   ├── levels.json         # Game levels definition
│   └── ...
├── src/
│   ├── main.py             # Main script to run the game
│   ├── ai/                 # AI search algorithms
│   │   ├── a_star.py
│   │   ├── bfs.py
│   │   └── ...
│   ├── game/               # Game logic
│   │   ├── levels.py
│   │   ├── state.py
│   │   └── ...
│   └── ui/                 # User interface components
│       ├── initial_screen.py
│       ├── playing_screen.py
│       └── ...
├── batch_run.py            # Script for running experiments
├── requirements.txt        # Python dependencies
└── README.md               # This file
```