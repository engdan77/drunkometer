import streamlit as st
import time
import datetime
import plotly.graph_objects as go


q = st.query_params
NAMN = q.get('NAMN', 'Daniels')
VIKT = q.get('VIKT', 80)
KON = q.get('KON', 'man')
GRAM_PER_GLAS = q.get('GRAM_PER_GLAS', 12)
DRYCK = q.get('DRYCK', 'ol')
BASE_PIC_SUFFIX = q.get('BASE_PIC_SUFFIX', 'goran')
BASE_PIC_URL = q.get('BASE_PIC_URL', 'https://raw.githubusercontent.com/engdan77/project_images/master/pics/')
PIC_SUFFIX = q.get('PIC_SUFFIX', '.png')

DRYCKER = {'ol': '🍺', 'vin': '🍷'}

if 'running' not in st.session_state:
    st.session_state.running = False

if 'count' not in st.session_state:
    st.session_state.count = 0

if 'dt_started' not in st.session_state:
    st.session_state.dt_started = datetime.datetime.now()

if 'drinks_dt' not in st.session_state:
    st.session_state.drinks_dt = []

if 'total_promille' not in st.session_state:
    st.session_state.total_promille = 0

if 'loop_count' not in st.session_state:
    st.session_state.loop_count = 0


def get_gauge(promille=0.0):
    fig = go.Figure()
    fig.add_trace(go.Indicator(
        mode="gauge+number+delta",  # Shows gauge, number, and change
        value=round(promille, 1),  # Current value
        title={'text': "Promille"},
        domain={'x': [0, 1], 'y': [0, 1]},  # Position within the figure
        gauge={
            'axis': {'range': [0, 2]},  # Gauge range
            'bar': {'color': "darkblue"},  # Color of the needle
            'steps': [
                {'range': [0, 0.3], 'color': 'green'},
                {'range': [0.3, 1.0], 'color': 'yellow'},
                {'range': [1.0, 1.5], 'color': 'orange'},
                {'range': [1.5, 2.0], 'color': 'red'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 1.8  # Threshold line
            }
        }
    ))
    return fig


def berakna_promille(antal, vikt, timmar=0, kon='man', alkhol_gram_per_glas=12):
    konstant = {'man': 0.7, 'kvinna': 0.6}
    promille = (antal * alkhol_gram_per_glas) / (vikt * konstant[kon])
    promille = promille - (timmar * 0.15)
    return max(0, promille)


def get_hours_elapsed(since_dt=None):
    if not since_dt:
        since_dt = st.session_state.dt_started
    now = datetime.datetime.now()
    time_elapsed = now - since_dt
    hours_elapsed = time_elapsed.total_seconds() / 3600
    return hours_elapsed


st.set_page_config()

now = datetime.datetime.now()
one_day = datetime.timedelta(days=1)
dt_tomorrow = (now + one_day) if 0 < now.hour <= 9 else now
hour_tomorrow = 9
minute_tomorrow = 0
running = True


def update_gauge():
    st.session_state.loop_count += 1
    st.plotly_chart(get_gauge(st.session_state.total_promille), width=300, key=f'promille_gauge_{st.session_state.loop_count}')


def update_image():
    if st.session_state.total_promille > 1.5:
        number = 3
    elif st.session_state.total_promille > 0.5:
        number = 2
    else:
        number = 1
    url = f'{BASE_PIC_URL}{BASE_PIC_SUFFIX}_{number}{PIC_SUFFIX}'
    st.image(url, width=200)


def update_promille():
    current_promille = 0
    for dt in st.session_state.drinks_dt:
        hours_since = get_hours_elapsed(dt)
        p = berakna_promille(antal=1, vikt=VIKT, timmar=hours_since, kon=KON, alkhol_gram_per_glas=GRAM_PER_GLAS)
        current_promille += p
    st.session_state.total_promille = current_promille


def start_timer():
    st.session_state['running'] = True


def increase():
    if st.session_state.count == 0:
        st.session_state.running = True
        st.session_state.dt_started = datetime.datetime.now()
    st.session_state.count += 1
    st.session_state.drinks_dt.append(datetime.datetime.now())
    st.session_state.loop_count += 1
    update_promille()
    with plot_spot:
        update_gauge()


def reset():
    st.session_state.running = False
    st.session_state.count = 0
    st.session_state.drinks_dt = []
    st.session_state.total_promille = 0

st.title(f'{NAMN} drunk-o-meter 🥴')

button_col1, button_col2 = st.columns(2)
with button_col1:
    st.button(label=f'Tar en {DRYCKER[DRYCK]}', on_click=increase)
with button_col2:
    st.button(label='Starta om ⏱️', on_click=reset)

st.markdown(f'Antal: {DRYCKER[DRYCK] * st.session_state.count}')

info_col1, info_col2 = st.columns(2)
with info_col1:
    time_elapsed = st.empty()
with info_col2:
    promille_in_body = st.empty()



col1, col2 = st.columns(2)
with col1:
    plot_spot = st.empty()
with col2:
    image_spot = st.empty()
with plot_spot:
    update_gauge()
with image_spot:
    update_image()


while 'running' in st.session_state and st.session_state.running is True:
    if st.session_state.count > 50:
        break
    hours_elapsed = get_hours_elapsed(st.session_state.dt_started)
    time_elapsed_delta = str(datetime.datetime.now() - st.session_state.dt_started).split('.')[0]
    timmar = hours_elapsed

    with info_col1:
        time_elapsed.write(f'Tid passerad: :blue[{time_elapsed_delta}]')
    with info_col2:
        promille_in_body.write(f'Promille: :blue[{st.session_state.total_promille:.2f} %]')
    time.sleep(1)

    if st.session_state.loop_count % 10 == 0:
        update_promille()
        with plot_spot:
            update_gauge()
    st.session_state.loop_count += 1