# Towers of Hanoi Explorer

Interactive Streamlit app that visualizes the classic Towers of Hanoi recursion puzzle.

## Features
- Dynamic rendering of three pegs and discs with smooth animations.
- Step-by-step controls, autoplay, and move jump slider.
- Adjustable number of discs (2-8) with live recalculation of move sequence.
- Sidebar facts showing move counts and complexity notes.
- Inline explanation of the recursive algorithm.

## Requirements

Install dependencies inside the project virtual environment:

```bash
pip install -r requirements.txt
```

## Run the App

Activate the virtual environment and start Streamlit:

```bash
source .venv/bin/activate
streamlit run streamlit_app.py
```

Once running, open the local URL printed in the terminal (typically `http://localhost:8501`).

## Project Structure

```
streamlit_app.py   # Streamlit UI and Towers of Hanoi visualization
README.md          # Project overview and usage instructions
requirements.txt   # Python dependencies
```

## How It Works

The app precomputes the recursive solution for the selected number of discs and replays each move. State is tracked with Streamlit session state so you can pause, step, or reboot the autoplay at any time.

## Contributing

- Fork or clone the repository.
- Create a virtual environment and install requirements.
- Submit PRs with clear descriptions and ensure the app runs locally.
