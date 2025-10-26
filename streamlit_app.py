import time
import streamlit as st

st.set_page_config(page_title="Towers of Hanoi Explorer", page_icon="TOH", layout="wide")

TOWER_CSS = """
<style>
body {
    background: #f7f9fc;
}
.section-header {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #5a6275;
    margin-bottom: 0.5rem;
}
.tower-wrapper {
    display: flex;
    justify-content: center;
    gap: 2.5rem;
    margin-top: 1.5rem;
    flex-wrap: wrap;
}
.tower {
    position: relative;
    width: 200px;
    padding: 1.5rem 1.25rem 1rem 1.25rem;
    border-radius: 16px;
    background: linear-gradient(180deg, #ffffff 0%, #eef2f6 100%);
    box-shadow: 0 18px 30px rgba(15, 34, 58, 0.08);
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: center;
    min-height: 320px;
}
.tower::before {
    content: attr(data-label);
    position: absolute;
    top: 0.75rem;
    left: 50%;
    transform: translateX(-50%);
    font-size: 0.85rem;
    font-weight: 600;
    color: #354052;
}
.tower .peg {
    position: absolute;
    top: 2.5rem;
    bottom: 1.25rem;
    width: 10px;
    background: linear-gradient(180deg, #d9e1ec 0%, #c6cfdb 100%);
    border-radius: 999px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 0;
}
.disc {
    height: 32px;
    border-radius: 999px;
    color: rgba(255, 255, 255, 0.95);
    font-weight: 600;
    font-size: 0.95rem;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 6px 0;
    box-shadow: 0 10px 16px rgba(12, 27, 51, 0.14);
    z-index: 1;
}
.disc.placeholder {
    visibility: hidden;
    width: 30%;
}
.move-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: #eef4ff;
    color: #264a9e;
    padding: 0.4rem 0.75rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 600;
}
</style>
"""

st.markdown(TOWER_CSS, unsafe_allow_html=True)

@st.cache_data
def compute_moves(num_discs: int) -> list[tuple[int, str, str]]:
    moves: list[tuple[int, str, str]] = []

    def solve(count: int, source: str, target: str, auxiliary: str) -> None:
        if count == 0:
            return
        solve(count - 1, source, auxiliary, target)
        moves.append((count, source, target))
        solve(count - 1, auxiliary, target, source)

    solve(num_discs, "A", "C", "B")
    return moves


def build_state(num_discs: int, moves: list[tuple[int, str, str]], upto: int) -> dict[str, list[int]]:
    pegs: dict[str, list[int]] = {"A": list(range(num_discs, 0, -1)), "B": [], "C": []}
    for index in range(upto):
        disc, source, target = moves[index]
        pegs[target].append(pegs[source].pop())
    return pegs


def render_towers(state: dict[str, list[int]], total_discs: int) -> None:
    tower_html = '<div class="tower-wrapper">'
    for label in ("A", "B", "C"):
        discs = state[label]
        disc_html = ""
        for disc in reversed(discs):
            width = 30 + (disc / total_discs) * 60
            hue = 205 + int((disc / total_discs) * 120)
            disc_html += (
                f'<div class="disc" style="width:{width}%; background: hsl({hue}, 72%, 54%);">'
                f'{disc}</div>'
            )
        placeholders = total_discs - len(discs)
        disc_html += "<div class='disc placeholder'></div>" * placeholders
        tower_html += f'<div class="tower" data-label="Tower {label}"><div class="peg"></div>{disc_html}</div>'
    tower_html += "</div>"
    st.markdown(tower_html, unsafe_allow_html=True)


def go_previous() -> None:
    st.session_state.step = max(0, st.session_state.step - 1)
    st.session_state.autoplay = False


def go_next(max_step: int) -> None:
    st.session_state.step = min(max_step, st.session_state.step + 1)
    st.session_state.autoplay = False


def reset_steps() -> None:
    st.session_state.step = 0
    st.session_state.autoplay = False


def toggle_autoplay() -> None:
    st.session_state.autoplay = not st.session_state.autoplay


if "num_discs" not in st.session_state:
    st.session_state.num_discs = 4
if "moves" not in st.session_state:
    st.session_state.moves = compute_moves(st.session_state.num_discs)
if "step" not in st.session_state:
    st.session_state.step = 0
if "autoplay" not in st.session_state:
    st.session_state.autoplay = False

st.title("Towers of Hanoi Explorer")
st.caption("Visualize the classic recursive puzzle one move at a time.")

with st.sidebar:
    st.markdown("<div class='section-header'>Setup</div>", unsafe_allow_html=True)
    selected_discs = st.slider("Number of discs", min_value=2, max_value=8, value=st.session_state.num_discs)
    if selected_discs != st.session_state.num_discs:
        st.session_state.num_discs = selected_discs
        st.session_state.moves = compute_moves(selected_discs)
        st.session_state.step = 0
        st.session_state.autoplay = False

    total_moves = len(st.session_state.moves)
    st.markdown("<div class='section-header'>Facts</div>", unsafe_allow_html=True)
    st.write(f"Moves required: **{total_moves} = 2^{st.session_state.num_discs} - 1**")
    st.write("Time complexity: **O(2^n)**")
    st.write("Space complexity: **O(n)** recursion depth")

moves = st.session_state.moves
max_step = len(moves)
st.session_state.step = min(st.session_state.step, max_step)
current_step = st.session_state.step

progress = 0.0 if max_step == 0 else current_step / max_step
st.progress(progress)

controls_left, controls_mid, controls_right, controls_play = st.columns([1, 1, 1, 1])
with controls_left:
    st.button("< Previous", on_click=go_previous, disabled=current_step == 0)
with controls_mid:
    st.button("Reset", on_click=reset_steps, disabled=current_step == 0)
with controls_right:
    st.button("Next >", on_click=lambda: go_next(max_step), disabled=current_step == max_step)
with controls_play:
    play_label = "Pause" if st.session_state.autoplay else "Play"
    st.button(play_label, on_click=toggle_autoplay, disabled=max_step == 0)

slider_value = st.slider("Jump to move", min_value=0, max_value=max_step, value=current_step, key="step_slider")
if slider_value != current_step:
    st.session_state.step = slider_value
    st.session_state.autoplay = False
    current_step = slider_value

state = build_state(st.session_state.num_discs, moves, current_step)
render_towers(state, st.session_state.num_discs)

if current_step == 0:
    move_text = "All discs start on Tower A."
elif current_step <= max_step:
    disc, source, target = moves[current_step - 1]
    move_text = f"Move {current_step}: Move disc {disc} from {source} -> {target}."
else:
    move_text = "All discs are now on Tower C."

st.markdown(f"<span class='move-badge'>{move_text}</span>", unsafe_allow_html=True)

with st.expander("See the recursive strategy"):
    st.write("""The solver repeatedly moves the top n-1 discs so the largest disc can travel directly to its destination.""")
    st.code(
        """
        def solve(n, source, target, auxiliary):
            if n == 0:
                return
            solve(n - 1, source, auxiliary, target)
            move_disc(source, target)
            solve(n - 1, auxiliary, target, source)
        """.strip(),
        language="python",
    )

if st.session_state.autoplay:
    if st.session_state.step < max_step:
        time.sleep(0.8)
        st.session_state.step += 1
        st.rerun()
    else:
        st.session_state.autoplay = False
