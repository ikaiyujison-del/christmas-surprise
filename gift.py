import streamlit as st
import random

# Set page config
st.set_page_config(page_title="A Christmas Wish for You ❤️", page_icon="✨")

# Custom CSS for the aesthetic
st.markdown("""
    <style>
    .main {
        background-color: #0a0e14;
        color: #fb7185;
        text-align: center;
    }
    .stButton>button {
        background-color: #be123c;
        color: white;
        border-radius: 25px;
        border: none;
        padding: 12px 30px;
        font-size: 18px;
        font-weight: bold;
    }
    .wish-box {
        background: rgba(190, 18, 60, 0.1);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #be123c;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

if 'wish_opened' not in st.session_state:
    st.session_state.wish_opened = False

def get_tree():
    stars = ["✨", "⭐", "🌟"]
    return f"""
        <div style="font-size: 50px; text-align: center;">
            {random.choice(stars)}<br>🎄<br>🎁
        </div>"""

st.title("Close your eyes and make a wish...")

if not st.session_state.wish_opened:
    st.markdown(get_tree(), unsafe_allow_html=True)
    if st.button("Unlock my Christmas Wish for us 💫"):
        st.session_state.wish_opened = True
        st.balloons()
        st.snow()
        st.rerun()
else:
    # 🎵 THE MUSIC PLAYER (Hidden)
    # This plays 'LDR' by Shoti automatically when the wish is opened
    st.markdown("""
        <iframe width="0" height="0" src="https://www.youtube.com/embed/UHH7b4-UkvI?autoplay=1&loop=1&playlist=UHH7b4-UkvI" 
        frameborder="0" allow="autoplay; encrypted-media" allowfullscreen></iframe>
    """, unsafe_allow_html=True)

    st.markdown(get_tree(), unsafe_allow_html=True)
    
    # THE REVEALED WISH
    st.markdown(f"""
    <div class="wish-box">
        <h2 style="color: #fb7185;">My Christmas Wish ❤️</h2>
        <p style="font-size: 20px; font-style: italic; color: white;">
            "As this song says, you're always on my mind. My only wish this Christmas 
            is that the miles between us disappear soon. Until then, I'm sending 
            you all my love through this screen."
        </p>
        <hr style="border-color: #be123c;">
        <p style="color: #f1f5f9; text-align: left;">
            ✨ <b>Our Future Wishes:</b><br>
            • To wake up next to you on Christmas morning.<br>
            • To never have to say 'I miss you' over a call again.<br>
            • To hold your heart as closely as I hold your memories.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.success("You are my favorite wish come true. I love you! ❤️")
    st.caption("Listening to: Shoti - LDR 🎵")

    if st.button("Close Wish"):
        st.session_state.wish_opened = False
        st.rerun()
