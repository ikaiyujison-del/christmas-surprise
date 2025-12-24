import streamlit as st
import random
import time

# Set page config for a romantic feel
st.set_page_config(page_title="A Christmas Wish for You ❤️", page_icon="✨")

# Custom CSS for a midnight-rose aesthetic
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
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #fb7185;
        transform: scale(1.05);
    }
    h1 {
        color: #fb7185 !important;
        font-family: 'Garamond', serif;
    }
    .wish-text {
        font-size: 20px;
        font-style: italic;
        color: #f1f5f9;
    }
    </style>
    """, unsafe_allow_html=True)

# Session state to track if the "Wish" has been opened
if 'wish_opened' not in st.session_state:
    st.session_state.wish_opened = False

# Function to create the animated tree with twinkling stars
def get_tree():
    stars = ["✨", "⭐", "🌟", "🔸", "🔹"]
    tree = f"""
        <div style="font-size: 45px; line-height: 1.3; text-align: center;">
            &nbsp;&nbsp;{random.choice(stars)}<br>
            &nbsp;🎄<br>
            &nbsp;{random.choice(stars)}🎄{random.choice(stars)}<br>
            🎄{random.choice(stars)}🎄{random.choice(stars)}🎄<br>
            {random.choice(stars)}🎄{random.choice(stars)}🎄{random.choice(stars)}<br>
            &nbsp;&nbsp;🎁
        </div>
    """
    return tree

# --- MAIN PAGE LAYOUT ---

st.title("Close your eyes and make a wish...")
st.write("---")

tree_placeholder = st.empty()

if not st.session_state.wish_opened:
    tree_placeholder.markdown(get_tree(), unsafe_allow_html=True)
    st.write("")
    if st.button("Unlock my Christmas Wish for us 💫"):
        st.session_state.wish_opened = True
        st.balloons()
        st.snow() # Adds falling snow effect to the browser!
        st.rerun()
else:
    # REVEALED STATE
    tree_placeholder.markdown(get_tree(), unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: rgba(190, 18, 60, 0.1); padding: 25px; border-radius: 15px; border: 1px solid #be123c;">
        <h2 style="color: #fb7185;">My Christmas Wish for You ❤️</h2>
        <p class="wish-text">
            "My wish isn't for something under the tree, but for the person 
            holding this phone. I wish for the miles between us to fade away, 
            for the screen to turn into a window, and for our next 'hello' 
            to be a hug that never ends."
        </p>
        <hr style="border-color: #be123c;">
        <p style="color: #f1f5f9; font-size: 18px;">
            ✨ <b>I wish for:</b><br>
            • More laughter on our late-night calls.<br>
            • The day we don't have to say 'goodbye' at the airport.<br>
            • A lifetime of making memories by your side.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    st.success("You are my favorite wish come true. Merry Christmas!")
    
    if st.button("Back to the Tree"):
        st.session_state.wish_opened = False
        st.rerun()

# --- FOOTER ---
st.write("---")
st.caption("Made with love, across the miles.")
