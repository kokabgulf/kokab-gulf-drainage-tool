
import streamlit as st

st.set_page_config(
    page_title="Drainage Maintenance Planner | Kokab Gulf",
    layout="wide"
)

def assess(symptoms):
    if "Wastewater overflow or backflow" in symptoms:
        return (
            "urgent",
            "Prompt assistance needed",
            "Avoid using affected fixtures, keep people away from wastewater, and contact a qualified drainage provider."
        )
    if "Multiple affected fixtures" in symptoms or "Repeated blockages" in symptoms:
        return (
            "inspection",
            "Arrange a drainage inspection",
            "Recurring or widespread symptoms may indicate a deeper restriction. Report affected fixtures and previous cleaning."
        )
    if symptoms:
        return (
            "monitor",
            "Monitor and investigate",
            "Record the symptoms and arrange assistance if they persist or worsen."
        )
    return (
        "none",
        "No symptoms selected",
        "Use the preventive maintenance checklist."
    )

st.title("Drainage Maintenance Planner")
st.caption("Kokab Gulf | Residential and commercial properties in the UAE")

st.markdown(
    "Identify drainage symptoms and prepare for a maintenance visit. "
    "Explore professional assistance from "
    "[Kokab Gulf for Drain Cleaning Services](https://en.kokabgulf.com/)."
)

st.caption("General maintenance guidance only. No personal information is collected.")

left, right = st.columns(2)

with left:

    st.subheader("Check Your Drainage Symptoms")

    symptoms = st.multiselect(
        "Select the symptoms affecting your property",
        [
            "Slow drainage",
            "Unpleasant odors",
            "Gurgling sounds",
            "Repeated blockages",
            "Multiple affected fixtures",
            "Wastewater overflow or backflow"
        ]
    )

    property_type = st.selectbox(
        "Property Type",
        ["Apartment", "Villa", "Commercial property", "Other"]
    )

    affected = st.multiselect(
        "Affected Fixtures",
        [
            "Kitchen sink",
            "Bathroom sink",
            "Shower",
            "Toilet",
            "Floor drain",
            "Shared drainage line"
        ]
    )

with right:

    st.subheader("Suggested Next Step")

    level, title, message = assess(symptoms)

    if level == "urgent":
        st.error(title)
    elif level in ("inspection", "monitor"):
        st.warning(title)
    else:
        st.info(title)

    st.write(message)

    st.markdown("**Maintenance Visit Summary**")

    summary = "\n".join([
        f"Property: {property_type}",
        "Affected fixtures: " + (", ".join(affected) or "Not specified"),
        "Symptoms: " + (", ".join(symptoms) or "Not specified"),
        "Suggested next step: " + title
    ])

    st.code(summary, language=None)

    st.download_button(
        "Download Visit Summary",
        summary,
        file_name="drainage-visit-summary.txt",
        mime="text/plain"
    )

st.divider()

st.header("Modern Drainage Maintenance Methods")

a, b, c = st.columns(3)

with a:
    st.subheader("Mechanical Cleaning")
    st.write(
        "Mechanical cleaning may remove localized obstructions "
        "depending on the material and condition of the pipe."
    )

with b:
    st.subheader("Water Jetting")
    st.write(
        "Water jetting can remove accumulated deposits from "
        "suitable drainage lines following professional assessment."
    )

with c:
    st.subheader("Camera Inspection")
    st.write(
        "Camera inspections help identify concealed pipe defects "
        "and recurring blockage locations."
    )

st.divider()

st.header("Preventive Maintenance Checklist")

tasks = [
    "Keep cooking grease and food waste out of sinks",
    "Use suitable strainers in drainage outlets",
    "Monitor recurring symptoms and affected fixtures",
    "Schedule an inspection when blockages persist"
]

completed = sum(
    st.checkbox(task, key=f"task_{i}")
    for i, task in enumerate(tasks)
)

st.progress(completed / len(tasks))

st.caption(
    f"{completed} of {len(tasks)} maintenance tasks checked"
)

st.divider()

st.header("Contact Kokab Gulf")

st.write("Service Area: United Arab Emirates")
st.write("Phone: +971 56 712 1544")
