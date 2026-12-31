# Python Projects

Small Python programs I designed and wrote by hand. Two of them started as optional extensions while I was taking Stanford's CS106A in summer 2026. Course assignments and their solutions are not included.

| Program | What it does |
| --- | --- |
| [`exam_designer.py`](exam_designer.py) | Builds a custom arithmetic exam. You choose the operations, and you pass after three correct answers in a row for each one. |
| [`parabola_simulation.py`](parabola_simulation.py) | Steps a projectile through time and draws its path from the speed and angle you enter. |
| [`karel_maze/`](karel_maze/) | Karel the robot searches a 20 × 20 maze by following the left-hand wall. |

A larger project that grew out of the same course has its own repository: [gpt-trader](https://github.com/Gordonlyn/gpt-trader), a terminal trading simulator with GPT suggestions.

## Run

Python 3.10 or later.

```
python3 exam_designer.py
python3 parabola_simulation.py
```

The parabola program needs Tkinter, which ships with most Python installers. Try start (50, 500), speed 80 and angle 45.

The maze needs the [stanfordkarel](https://pypi.org/project/stanfordkarel/) library:

```
cd karel_maze
pip install -r requirements.txt
python3 karel_maze.py
```

## Known limits

- The maze walker keeps no memory of where it has been, so in a maze with loops it can circle forever.
- The parabola uses simple time steps with no air resistance.

## Author

Yinan Gordon Liu
