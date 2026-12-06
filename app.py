
import streamlit as st
import database

# Page configuration
st.set_page_config(
    page_title="Film Production Assistant",
    page_icon="🎬",
    layout="wide"
)

# Initialize database
database.initialize_database()

# Application title
st.title("🎬 Film-Production Location Assistant")

st.write(
    "A Conversational AI assistant for managing "
    "filming locations, permits and bookings."
)

st.divider()

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Home",
        "View Locations",
        "Check Permit Status"
    ]
)

# Home page
if menu == "Home":

    st.subheader("Welcome!")

    st.write(
        "Use this application to explore filming locations "
        "and check their permit information."
    )

    summary = database.database_summary()

    col1, col2, col3 = st.columns(3)

    col1.metric("Locations", summary["locations"])
    col2.metric("Permits", summary["permits"])
    col3.metric("Bookings", summary["bookings"])

# View locations
elif menu == "View Locations":

    st.subheader("Available Location Records")

    locations = database.get_all_locations()

    if locations:
        st.dataframe(
            locations,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No location records found.")

# Check permit status
elif menu == "Check Permit Status":

    st.subheader("Permit Status Checker")

    location_id = st.text_input(
        "Enter Location ID",
        placeholder="Example: L001"
    )

    if st.button("Check Permit"):

        if location_id.strip():

            result = database.get_permit_status(
                location_id.strip().upper()
            )

            if result:

                st.write(
                    "Location:",
                    result["location_name"]
                )

                status = result["permit_status"]

                if status == "Approved":
                    st.success("Permit Approved")

                elif status == "Pending":
                    st.warning("Permit Pending")

                elif status == "Rejected":
                    st.error("Permit Rejected")

                else:
                    st.info("No permit record available.")

            else:
                st.error("Location ID not found.")

        else:
            st.warning("Please enter a Location ID.")

st.divider()

st.caption(
    "BITS Pilani WILP | AIMLCZG521 | Group 72"
)

