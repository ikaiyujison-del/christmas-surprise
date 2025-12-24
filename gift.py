import streamlit as st
import random
import time

# Set page config for a romantic feel
st.set_page_config(page_title="For My Favorite Person ❤️", page_icon="🎄")

# Custom CSS to make it look beautiful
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
        border-radius: 20px;
        border: 2px solid #fb7185;
        padding: 10px 24px;
    }
    .stButton>button:hover {
        background-color: #fb7185;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("Merry Christmas, My Love! ❤️")
st.write("Even though we are miles apart, you are right here in my heart.")

# 1. The Visual: A Twinkling Tree
# We use emojis for a web-friendly version that works on mobile!
tree_placeholder = st.empty()

if 'opened' not in st.session_state:
    st.session_state.opened = False

# Animation Logic
def draw_tree():
    lights = ["🔴", "🟡", "🔵", "⚪", "🟢"]
    tree = f"""
        <div style="font-size: 40px; line-height: 1.2;">
            &nbsp;&nbsp;&nbsp;&nbsp;⭐<br>
            &nbsp;&nbsp;&nbsp;🎄<br>
            &nbsp;&nbsp;{random.choice(lights)}🎄{random.choice(lights)}<br>
            &nbsp;🎄{random.choice(lights)}🎄{random.choice(lights)}🎄<br>
            {random.choice(lights)}🎄{random.choice(lights)}🎄{random.choice(lights)}🎄{random.choice(lights)}<br>
            &nbsp;&nbsp;&nbsp;🎁
        </div>
    """
    return tree

# 2. The Interaction
if not st.session_state.opened:
    tree_placeholder.markdown(draw_tree(), unsafe_allow_html=True)
    if st.button("Click to open your gift 🎁"):
        st.session_state.opened = True
        st.balloons() # Festive animation!
        st.rerun()
else:
    # Revealed State
    st.markdown(draw_tree(), unsafe_allow_html=True)
    st.header("Distance means so little when someone means so much.")
    
    st.info("""
    ### 🎫 Your Christmas Vouchers:
    * **The First Hug:** Valid for 100 seconds (or more) the moment I see you.
    * **Midnight Date:** One all-night FaceTime movie marathon.
    * **The Escape:** One round-trip ticket to come see me.
    """)
    
    st.success("I love you more than all the miles between us! ❤️")
    
    if st.button("Close Gift"):
        st.session_state.opened = False
        st.rerun()