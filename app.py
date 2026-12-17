import html
from dotenv import load_dotenv
import requests
import streamlit as st
import os

st.set_page_config(
    page_title='Weather App - Aaryan Patel',
    page_icon='🌤️',
    layout='wide',
)

load_dotenv()
API_KEY = os.getenv('WEATHER_API_KEY')

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #edf4ff;
        --muted: #91a5c1;
        --line: rgba(165, 190, 225, .13);
        --panel: rgba(17, 31, 54, .76);
        --cyan: #7de1ed;
    }
    @keyframes sky-background-drift {
        from {
            background-position: 0% 0%, 100% 100%, 0 0, 0 0, 0 0, 0 0, 0 0, 0 0;
        }
        to {
            background-position: 100% 80%, 0% 0%, 420px 360px, -390px 280px,
                310px -440px, -280px -360px, 520px -240px, -460px 480px;
        }
    }
    @keyframes fade-up {
        from { opacity: 0; transform: translateY(14px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes icon-float {
        0%, 100% { transform: translateY(0) rotate(-3deg); }
        50% { transform: translateY(-9px) rotate(3deg); }
    }
    @keyframes glow-pulse {
        0%, 100% { box-shadow: 0 0 0 rgba(87, 216, 225, 0); }
        50% { box-shadow: 0 0 22px rgba(87, 216, 225, .16); }
    }
    @keyframes orbit {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    @keyframes ambient-glow {
        0%, 100% { opacity: .5; transform: translate3d(0, 0, 0) scale(.96); }
        50% { opacity: .9; transform: translate3d(-12px, 8px, 0) scale(1.06); }
    }
    .stApp {
        background:
            radial-gradient(ellipse at 82% 4%, rgba(52, 94, 177, .3), transparent 34rem),
            radial-gradient(ellipse at 5% 38%, rgba(24, 129, 154, .19), transparent 33rem),
            radial-gradient(2px 2px at 12% 18%, rgba(213, 237, 255, .9) 99%, transparent),
            radial-gradient(2px 2px at 44% 72%, rgba(125, 225, 237, .8) 99%, transparent),
            radial-gradient(1.5px 1.5px at 78% 30%, rgba(213, 237, 255, .85) 99%, transparent),
            radial-gradient(2px 2px at 91% 83%, rgba(150, 179, 255, .8) 99%, transparent),
            radial-gradient(1.5px 1.5px at 29% 92%, rgba(213, 237, 255, .7) 99%, transparent),
            radial-gradient(2px 2px at 64% 11%, rgba(125, 225, 237, .75) 99%, transparent),
            #080f1c;
        background-size:
            140% 140%, 150% 150%, 510px 470px, 640px 590px,
            570px 530px, 710px 650px, 620px 570px, 760px 690px;
        background-repeat:
            no-repeat, no-repeat, repeat, repeat, repeat, repeat, repeat, repeat;
        animation: sky-background-drift 48s ease-in-out infinite alternate;
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }
    .block-container {
        max-width: 1120px;
        padding: 2rem 2rem 3.5rem;
    }
    [data-testid="stHeader"] { background: transparent; }
    .brandbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: .2rem 0 2.4rem;
        animation: fade-up .65s ease-out both;
    }
    .brand {
        display: flex;
        align-items: center;
        gap: .7rem;
        color: #e8f2ff;
        font-family: 'Manrope', sans-serif;
        font-size: .95rem;
        font-weight: 800;
        letter-spacing: .01em;
    }
    .brand-mark {
        display: grid;
        place-items: center;
        width: 2.1rem;
        height: 2.1rem;
        border: 1px solid rgba(125, 225, 237, .25);
        border-radius: 10px;
        background: linear-gradient(145deg, rgba(69, 183, 210, .22), rgba(92, 116, 218, .24));
        color: var(--cyan);
        font-size: 1.15rem;
        animation: glow-pulse 3.6s ease-in-out infinite;
    }
    .live-pill {
        border: 1px solid rgba(125, 225, 237, .18);
        border-radius: 999px;
        background: rgba(35, 122, 141, .1);
        color: #91e8e9;
        font-size: .66rem;
        font-weight: 700;
        letter-spacing: .13em;
        padding: .48rem .75rem;
        animation: glow-pulse 3.6s ease-in-out infinite;
    }
    .intro { padding: .8rem 0 1.25rem; animation: fade-up .75s .08s ease-out both; }
    .eyebrow {
        color: #76cbdc;
        font-size: .7rem;
        font-weight: 700;
        letter-spacing: .2em;
        text-transform: uppercase;
    }
    .intro h1 {
        color: #f3f7ff;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2.4rem, 5vw, 4.1rem);
        font-weight: 700;
        letter-spacing: -.065em;
        line-height: 1.08;
        margin: .75rem 0 .65rem;
    }
    .intro p {
        color: var(--muted);
        font-size: 1.04rem;
        margin: 0;
    }
    div[data-testid="stTextInput"] label { display: none; }
    div[data-testid="stTextInput"] input {
        min-height: 3.25rem;
        border: 1px solid rgba(164, 190, 227, .2);
        border-radius: 12px;
        background: rgba(16, 29, 49, .9);
        color: #f0f6ff;
        font-size: .95rem;
        transition: border-color .2s ease, box-shadow .2s ease, background .2s ease;
    }
    div[data-testid="stTextInput"] input:focus {
        border-color: rgba(125, 225, 237, .65);
        box-shadow: 0 0 0 1px rgba(125, 225, 237, .25);
    }
    div.stButton > button {
        min-height: 3.25rem;
        border: 1px solid rgba(143, 226, 238, .45);
        border-radius: 12px;
        background: linear-gradient(110deg, #39a9c5, #527ee4);
        background-size: 160% 160%;
        background-position: 0% 50%;
        box-shadow: 0 8px 26px rgba(48, 132, 198, .2);
        color: #fff;
        font-weight: 700;
        transition: background-position .35s ease, box-shadow .25s ease, transform .2s ease;
    }
    div.stButton > button:hover {
        border-color: #9cecf1;
        background-position: 100% 50%;
        color: #fff;
        box-shadow: 0 11px 32px rgba(48, 152, 210, .35);
        transform: translateY(-1px);
    }
    .weather-card {
        position: relative;
        overflow: hidden;
        min-height: 300px;
        margin: 1.8rem 0 1.25rem;
        padding: 2rem 2.25rem;
        border: 1px solid rgba(173, 206, 243, .2);
        border-radius: 26px;
        background:
            radial-gradient(circle at 82% 40%, rgba(95, 169, 239, .3), transparent 13rem),
            linear-gradient(118deg, #142643 0%, #173c60 54%, #244e78 100%);
        box-shadow: 0 22px 65px rgba(0, 0, 0, .22);
        animation: fade-up .8s cubic-bezier(.2, .75, .25, 1) both;
        transition: box-shadow .3s ease, transform .3s ease;
    }
    .weather-card:hover {
        box-shadow: 0 28px 76px rgba(0, 0, 0, .3), 0 0 36px rgba(66, 165, 215, .12);
        transform: translateY(-3px);
    }
    .weather-card:before {
        position: absolute;
        top: 1.5rem;
        right: 4rem;
        width: 15rem;
        height: 15rem;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(111, 204, 242, .24), rgba(87, 144, 228, .08) 45%, transparent 72%);
        content: '';
        filter: blur(7px);
        pointer-events: none;
        animation: ambient-glow 7s ease-in-out infinite;
    }
    .weather-card:after {
        position: absolute;
        top: -105px;
        right: -40px;
        width: 340px;
        height: 340px;
        border: 1px solid rgba(217, 240, 255, .09);
        border-radius: 50%;
        box-shadow: 0 0 0 32px rgba(217, 240, 255, .025), 0 0 0 68px rgba(217, 240, 255, .02);
        content: '';
        pointer-events: none;
        animation: orbit 50s linear infinite;
    }
    .weather-card-content { position: relative; z-index: 1; }
    .weather-card-top {
        display: flex;
        justify-content: space-between;
        color: #b6cce3;
        font-size: .7rem;
        font-weight: 700;
        letter-spacing: .16em;
        text-transform: uppercase;
    }
    .location {
        margin-top: 1.1rem;
        color: #f5f8ff;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.45rem, 3vw, 2rem);
        font-weight: 700;
        letter-spacing: -.04em;
    }
    .condition {
        margin-top: .2rem;
        color: #b8cce1;
        font-size: 1rem;
        text-transform: capitalize;
    }
    .temperature-row { display: flex; align-items: flex-start; margin-top: 1rem; }
    .weather-icon {
        margin: .6rem 1rem 0 0;
        font-size: 3.3rem;
        filter: drop-shadow(0 8px 18px rgba(255, 219, 132, .2));
        animation: icon-float 4s ease-in-out infinite;
    }
    .temperature {
        color: #fff;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(5rem, 11vw, 7.6rem);
        font-weight: 500;
        letter-spacing: -.09em;
        line-height: .95;
    }
    .unit {
        margin: .55rem 0 0 .35rem;
        color: #c7d9ec;
        font-size: 1.6rem;
    }
    .feels {
        margin-top: 1.05rem;
        color: #c6d6e8;
        font-size: .88rem;
    }
    .section-label {
        margin: 1.9rem 0 .9rem;
        color: #a7bbd5;
        font-size: .68rem;
        font-weight: 700;
        letter-spacing: .18em;
        text-transform: uppercase;
    }
    .detail-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: .85rem;
    }
    .detail-card {
        min-height: 115px;
        padding: 1.15rem 1.2rem;
        border: 1px solid var(--line);
        border-radius: 17px;
        background: var(--panel);
        box-shadow: 0 10px 28px rgba(0, 0, 0, .1);
        animation: fade-up .55s ease-out both;
        transition: border-color .25s ease, background .25s ease, box-shadow .25s ease, transform .25s ease;
    }
    .detail-card:nth-child(1) { animation-delay: .08s; }
    .detail-card:nth-child(2) { animation-delay: .16s; }
    .detail-card:nth-child(3) { animation-delay: .24s; }
    .detail-card:nth-child(4) { animation-delay: .32s; }
    .detail-card:hover {
        border-color: rgba(125, 225, 237, .4);
        background: rgba(23, 45, 72, .9);
        box-shadow: 0 16px 34px rgba(0, 0, 0, .22), 0 0 20px rgba(71, 189, 208, .08);
        transform: translateY(-5px);
    }
    .detail-label {
        color: #8ea4c0;
        font-size: .68rem;
        font-weight: 700;
        letter-spacing: .12em;
        text-transform: uppercase;
    }
    .detail-value {
        margin-top: .7rem;
        color: #edf5ff;
        font-family: 'Manrope', sans-serif;
        font-size: 1.45rem;
        font-weight: 700;
        letter-spacing: -.04em;
    }
    .detail-note { margin-top: .12rem; color: #7f95b1; font-size: .75rem; }
    .empty-state {
        margin-top: 1.8rem;
        padding: 2.2rem 1rem;
        border: 1px dashed rgba(159, 189, 225, .22);
        border-radius: 22px;
        background: rgba(14, 26, 44, .42);
        text-align: center;
        animation: fade-up .7s ease-out both;
    }
    .empty-icon { font-size: 2rem; }
    .empty-title {
        margin-top: .65rem;
        color: #e5effb;
        font-family: 'Manrope', sans-serif;
        font-size: 1.1rem;
        font-weight: 700;
    }
    .empty-copy { margin-top: .3rem; color: #8fa4bf; font-size: .88rem; }
    .footer {
        margin-top: 2.5rem;
        color: #647a96;
        font-size: .75rem;
        text-align: center;
    }
    @media (max-width: 700px) {
        .block-container { padding: 1.2rem 1rem 2.5rem; }
        .brandbar { padding-bottom: 1.6rem; }
        .weather-card { min-height: 270px; padding: 1.5rem; }
        .weather-card:after { right: -190px; }
        .weather-card-top span:last-child { display: none; }
        .detail-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .65rem; }
        .detail-card { min-height: 102px; padding: .95rem; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="brandbar">
        <div class="brand"><span class="brand-mark">✦</span>WEATHER STUDIO</div>
        <div class="live-pill">● &nbsp; LIVE CONDITIONS</div>
    </div>
    <div class="intro">
        <div class="eyebrow">Your world, in real time</div>
        <h1>Find your forecast.</h1>
        <p>A little more clarity for whatever the day brings.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

search_col, button_col = st.columns([4, 1.25], gap='small')
with search_col:
    city = st.text_input(
        'City',
        placeholder='Search a city — e.g. Ankleshwar, Mumbai, Pune',
        label_visibility='collapsed',
    ).strip()
with button_col:
    fetch_weather = st.button('Search  →', use_container_width=True)

if fetch_weather:
    if not city:
        st.warning('Enter a city name to see its weather.')
    else:
        api_url = (
            'https://api.openweathermap.org/data/2.5/weather'
            f'?q={city}&units=metric&appid={API_KEY}'
        )
        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            current = data['main']
            wind = data['wind']
            weather_data = data['weather'][0]
            location = html.escape(f"{data['name']}, {data['sys']['country']}")
            condition = html.escape(weather_data['description'])
            temperature = round(current['temp'])
            feels_like = round(current['feels_like'])
            humidity = current['humidity']
            wind_speed = wind['speed']
            pressure = current['pressure']
            visibility = data.get('visibility')
            visibility_text = f'{visibility / 1000:g} km' if visibility is not None else '—'
            icon_by_condition = {
                'Clear': '☀️',
                'Clouds': '☁️',
                'Rain': '🌧️',
                'Drizzle': '🌦️',
                'Thunderstorm': '⛈️',
                'Snow': '❄️',
                'Mist': '🌫️',
                'Smoke': '🌫️',
                'Haze': '🌫️',
                'Dust': '🌪️',
                'Fog': '🌫️',
                'Sand': '🌪️',
                'Ash': '🌋',
                'Squall': '💨',
                'Tornado': '🌪️',
            }
            icon = icon_by_condition.get(weather_data['main'], '🌤️')

            st.markdown(
                f"""
                <div class="weather-card">
                    <div class="weather-card-content">
                        <div class="weather-card-top">
                            <span>Current weather</span><span>METRIC · CELSIUS</span>
                        </div>
                        <div class="location">{location}</div>
                        <div class="condition">{condition}</div>
                        <div class="temperature-row">
                            <span class="weather-icon">{icon}</span>
                            <span class="temperature">{temperature}</span>
                            <span class="unit">°C</span>
                        </div>
                        <div class="feels">Feels like {feels_like}° &nbsp;·&nbsp;
                            High {round(current['temp_max'])}° &nbsp;·&nbsp;
                            Low {round(current['temp_min'])}°
                        </div>
                    </div>
                </div>
                <div class="section-label">The details</div>
                <div class="detail-grid">
                    <div class="detail-card">
                        <div class="detail-label">Humidity</div>
                        <div class="detail-value">{humidity}%</div>
                        <div class="detail-note">Moisture in the air</div>
                    </div>
                    <div class="detail-card">
                        <div class="detail-label">Wind</div>
                        <div class="detail-value">{wind_speed:g} <span style="font-size:.85rem">m/s</span></div>
                        <div class="detail-note">Current wind speed</div>
                    </div>
                    <div class="detail-card">
                        <div class="detail-label">Pressure</div>
                        <div class="detail-value">{pressure} <span style="font-size:.85rem">hPa</span></div>
                        <div class="detail-note">Atmospheric pressure</div>
                    </div>
                    <div class="detail-card">
                        <div class="detail-label">Visibility</div>
                        <div class="detail-value">{visibility_text}</div>
                        <div class="detail-note">Distance you can see</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.error('Could not find that city. Check the spelling and try again.')
else:
    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-icon">🌌</div>
            <div class="empty-title">The sky is yours to explore</div>
            <div class="empty-copy">Search for a city above to see its current conditions.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    '<div class="footer">Weather data for wherever you are curious about.</div>',
    unsafe_allow_html=True,
)
