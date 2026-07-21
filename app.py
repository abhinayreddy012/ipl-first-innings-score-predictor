import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="Ipl Score Predictor",
    page_icon="🏏",
    layout="centered"
)
st.title("Ipl Score Predictor")
st.markdown("Predict the final first innings total based on current match situation")

pipe=pickle.load(open("model/pipe.pkl","rb"))
final_df=pd.read_csv("final_df.csv")

teams=sorted(final_df["batting_team"].unique())
venues=sorted(final_df["venue"].unique())

batting_team=st.selectbox(
    "Select Batting Team",
    teams
)
bowling_team=st.selectbox(
    "Select Bowling Team",
    teams
)
venue=st.selectbox(
    "Select Venue",
    venues
)
current_score=st.number_input(
    "Current Score",
    min_value=0
)
overs_completed=st.number_input(
    "Overs Completed",
    min_value=0.0,
    step=0.1,
    format="%.1f"
)
wickets_fallen=st.number_input(
    "Wickets Fallen",
    min_value=0
)
last_5_over_runs=st.number_input(
    "Runs In Last 5 Overs",
    min_value=0
)
last_5_over_wickets=st.number_input(
    "Wickets In Last 5 Overs",
    min_value=0
)

if st.button("Predict Score"):
    if batting_team==bowling_team:
        st.error("Please Select Two Different Teams")
        st.stop()

    completed_overs = int(overs_completed)
    balls = round((overs_completed - completed_overs) * 10)

    if overs_completed > 20:
        st.error("Overs cannot be more than 20.")
        st.stop()

    if balls < 0 or balls > 5:
        st.error("Invalid over! Balls can only be between 0 and 5.")
        st.stop()

    if completed_overs == 20 and balls != 0:
        st.error("An innings ends at 20.0 overs.")
        st.stop()

    balls_bowled = completed_overs * 6 + balls
    balls_left = 120 - balls_bowled
    wickets_left = 10 - wickets_fallen

    if overs_completed == 0:
        CRR = 0
    else:
        CRR = current_score / overs_completed

    input_df = pd.DataFrame({
        "batting_team": [batting_team],
        "bowling_team": [bowling_team],
        "venue": [venue],
        "current_score": [current_score],
        "last_5_over_runs": [last_5_over_runs],
        "last_5_over_wickets": [last_5_over_wickets],
        "balls_left": [balls_left],
        "wickets_left": [wickets_left],
        "CRR": [CRR]
    })

    prediction = pipe.predict(input_df)
    st.success(f"Predicted Score: {round(prediction[0])}")