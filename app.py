st.write(
    "This tool is for a Carolinas charter captain deciding the evening before "
    "whether to run a booked trip or offer a reschedule. It estimates the "
    "chance that the trip will meet the model's definition of productive; it "
    "does not predict an exact catch or assess whether conditions are safe."
)
st.subheader("What to enter")
st.write(
    "In the Predict tab, enter the trip details and the conditions you expect "
    "at departure, using information available the evening before:"
)
st.markdown(
    "- **Trip details:** inshore or offshore, month, target species, and party size. "
    "Trip length is set automatically from trip type.\n"
    "- **Timing and recent conditions:** tide stage, moon phase, days since the "
    "last front, and the trailing 3-day catch rate for this trip type.\n"
    "- **Weather and water:** forecast wind, wave height, and air temperature, "
    "plus the available water temperature."
)
st.caption(
    "The probability is an estimate based on synthetic data. In that data, a "
    "productive trip means at least 2 keepers per angler inshore or 4 offshore. "
    "The suggested action compares the estimate with a cost-based threshold; "
    "use it as decision support, not a guarantee or a substitute for your judgment."
)
