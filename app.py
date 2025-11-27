import streamlit as st
from views.login import login_page
from views.dashboard import dashboard_page
from views.single_tweet import single_tweet_page
from views.batch_upload import batch_upload_page
from views.home import home_page
from views.profile import profile_page

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'page' not in st.session_state:
    st.session_state['page'] = 'Home'

# Show login if not logged in
if not st.session_state['logged_in']:
    login_page()  # This should set st.session_state['logged_in'] = True when login succeeds
else:
    # Sidebar navigation
    page = st.sidebar.radio(
        "Navigation",
        ["Home", "Single Tweet", "Batch Upload", "Dashboard", "Profile", "Logout"],
        index=["Home", "Single Tweet", "Batch Upload", "Dashboard", "Profile", "Logout"].index(st.session_state['page'])
    )
    st.session_state['page'] = page

    # Handle pages
    if page == "Home":
        home_page()
    elif page == "Single Tweet":
        single_tweet_page(st.session_state['username'])
    elif page == "Batch Upload":
        batch_upload_page(st.session_state['username'])
    elif page == "Dashboard":
        dashboard_page(st.session_state['username'])
    elif page == "Profile":
        profile_page(st.session_state['username'])
    elif page == "Logout":
        st.session_state['logged_in'] = False
        st.session_state['username'] = None
        st.rerun()
        #st.experimental_rerun = None  # no need to rerun, just reload app manually
