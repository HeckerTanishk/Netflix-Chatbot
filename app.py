import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Netflix Chatbot",
    page_icon="🎬",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.main{
    background-color:#141414;
}
h1,h2,h3{
    color:white;
}
.stButton>button{
    width:100%;
    border-radius:10px;
    height:45px;
    background:#E50914;
    color:white;
    font-size:18px;
}
.result{
    background:#222;
    padding:15px;
    border-radius:10px;
    color:white;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Session State
# -----------------------------
if "state" not in st.session_state:
    st.session_state.state = "home"

# -----------------------------
# Title
# -----------------------------
st.title("🎬 Netflix Recommendation Chatbot")

st.write("Welcome to Netflix Chatbot!")
st.write("Find Movies & TV Shows instantly.")

st.divider()

# -----------------------------
# HOME
# -----------------------------
if st.session_state.state == "home":

    genre = st.selectbox(
        "Choose a Category",
        [
            "Select",
            "Action",
            "Comedy",
            "Romance",
            "Horror",
            "Series",
            "Trending"
        ]
    )

    if st.button("Show Recommendations"):

        if genre == "Action":
            st.session_state.state = "action"

        elif genre == "Comedy":
            st.session_state.state = "comedy"

        elif genre == "Romance":
            st.session_state.state = "romance"

        elif genre == "Horror":
            st.session_state.state = "horror"

        elif genre == "Series":
            st.session_state.state = "series"

        elif genre == "Trending":
            st.session_state.state = "trending"

        else:
            st.warning("Please choose a category.")

        st.rerun()

# -----------------------------
# ACTION
# -----------------------------
elif st.session_state.state == "action":

    st.header("🔥 Action Movies")

    option = st.radio(
        "Choose Action Type",
        [
            "Superhero",
            "Spy",
            "Military"
        ]
    )

    if st.button("Recommend"):

        if option == "Superhero":

            st.success("""
Spider-Man

Avengers Endgame
""")

        elif option == "Spy":

            st.success("""
The Gray Man

Heart of Stone
""")

        else:

            st.success("""
Extraction

Triple Frontier
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# COMEDY
# -----------------------------
elif st.session_state.state == "comedy":

    st.header("😂 Comedy Movies")

    option = st.radio(
        "Choose Comedy Type",
        [
            "Family",
            "Romantic",
            "Dark Comedy"
        ]
    )

    if st.button("Recommend"):

        if option == "Family":

            st.success("""
Leo

Minions
""")

        elif option == "Romantic":

            st.success("""
Love Hard

Holidate
""")

        else:

            st.success("""
Don't Look Up

Glass Onion
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# ROMANCE
# -----------------------------
elif st.session_state.state == "romance":

    st.header("❤️ Romance Movies")

    option = st.radio(
        "Choose Romance Type",
        [
            "Teen Romance",
            "Romantic Drama"
        ]
    )

    if st.button("Recommend"):

        if option == "Teen Romance":

            st.success("""
The Kissing Booth

To All The Boys I've Loved Before
""")

        else:

            st.success("""
Marriage Story

Purple Hearts
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# HORROR
# -----------------------------
elif st.session_state.state == "horror":

    st.header("👻 Horror Movies")

    option = st.radio(
        "Choose Horror Type",
        [
            "Zombie",
            "Psychological",
            "Supernatural"
        ]
    )

    if st.button("Recommend"):

        if option == "Zombie":

            st.success("""
Army of the Dead

Alive
""")

        elif option == "Psychological":

            st.success("""
Bird Box

The Platform
""")

        else:

            st.success("""
Incantation

The Ritual
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# SERIES
# -----------------------------
elif st.session_state.state == "series":

    st.header("📺 Netflix Series")

    option = st.radio(
        "Choose Series",
        [
            "Thriller",
            "Sci-Fi",
            "Crime"
        ]
    )

    if st.button("Recommend"):

        if option == "Thriller":

            st.success("""
Mindhunter

You
""")

        elif option == "Sci-Fi":

            st.success("""
Stranger Things

Dark
""")

        else:

            st.success("""
Money Heist

Narcos
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# TRENDING
# -----------------------------
elif st.session_state.state == "trending":

    st.header("🔥 Trending on Netflix")

    st.success("""
Wednesday

Squid Game

Berlin
""")

    if st.button("⬅ Back"):
        st.session_state.state = "home"
        st.rerun()

# -----------------------------
# Footer
# -----------------------------
st.divider()
st.caption("🎬 Netflix Recommendation Chatbot | Built using Streamlit")