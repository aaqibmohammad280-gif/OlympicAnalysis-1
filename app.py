import streamlit as st
import pandas as pd
import numpy as np
import preprocessor,helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff



df= pd.read_csv("athlete_events.csv")
region_df = pd.read_csv("noc_regions.csv")

df= preprocessor.preprocess(df,region_df)
st.sidebar.title("Olympic Analysis")
user_menu = st.sidebar.radio(
    "SELECT AN OPTION",
    ("Medal Tally","Overall Analysis","Country wise Analysis","Athelete wise Analysis")
)
#st.dataframe(df)
if user_menu == "Medal Tally":
    st.sidebar.header("Medal Tally")
    years,country =helper.country_year_list(df)
    selected_year = st.sidebar.selectbox("Select Years",years )
    selected_country = st.sidebar.selectbox("Select Country",country )

    medal_tally= helper.fetch_medal_tally(df,selected_year,selected_country)
    if selected_year=="Overall" and selected_country=="Overall":
        st.title("Overall Tally")
    if selected_year=="Overall" and selected_country !="Overall":
        st.title(selected_country + " Overall  Perfomance")
    if selected_year!="Overall" and selected_country =="Overall":
        st.title(" Medal Tally in " + str(selected_year) + " olympics")
    if selected_year!="Overall" and selected_country !="Overall":
        st.title(selected_country + " performance in " + str(selected_year)+" olympics")
    st.table(medal_tally)
if user_menu == "Overall Analysis":
    paricipating_nations = df["region"].unique().shape[0]
    no_of_atheletes = df["Name"].unique().shape[0]
    no_of_cities = df["City"].unique().shape[0]
    no_of_editions = df["Year"].unique().shape[0]-1
    no_of_events = df["Event"].unique().shape[0]

    st.title("Top Analysis")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.title("Editions")
        st.header(no_of_editions)
    with col2:
        st.title("Events")
        st.header(no_of_events)
    with col3:
        st.title("cities")
        st.header(no_of_cities)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.title("Participating Nations")
        st.header(paricipating_nations)
    with col2:
        st.title("Total Atheletes")
        st.header(no_of_atheletes)


    nations_over_time = helper.participating_nations_over_time(df)
    fig = px.line(nations_over_time,x="Year",y="count")
    st.title("Participating Nations over the years")
    st.plotly_chart(fig)
    fig.show()

    events_over_time = helper.Events_over_time(df,"region")
    fig1 = px.line(events_over_time, x="Year", y="count")
    st.title("Events over the years")
    st.plotly_chart(fig1)
    fig.show()
    Atheltes_over_time = helper.Atheletes_over_time(df)
    fig2 = px.line(Atheltes_over_time, x="Year", y="count")
    st.title("No Of Atheletes over the years")
    st.plotly_chart(fig2)
    fig.show()

    st.title(" No of sports over time")
    fig,axis = plt.subplots(figsize=(25,25))
    x = df.drop_duplicates(["Year", "Event", "Sport"])
    ax = sns.heatmap(x.pivot_table(index="Sport", columns="Year", values="Event", aggfunc="count").fillna(0),annot=True)
    st.pyplot(fig)



    st.sidebar.title("Most sucessful atheletes  accross a sport")
    sport_list = df["Sport"].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,"Overall")
    selected_support = st.sidebar.selectbox("Select Sport",sport_list)
    x = helper.Most_sucessful_acros_sports(df,selected_support)
    st.table(x)


if user_menu == "Country wise Analysis":
    st.sidebar.title("Country wise Analysis")
    countries = sorted(df["region"].dropna().unique().tolist())
    selected_country = st.sidebar.selectbox("Select Country",countries)
    country_df = helper.countrywise_medal_tally(df,selected_country)
    fig3 = px.line(country_df, x="Year", y="Medal")
    plt.figure(figsize=(20,20))
    st.title("medal_tally of "  + selected_country + " over the years")
    st.plotly_chart(fig3)
    fig3.show()

    pt = helper.country_event_heatmap(df,selected_country)
    st.title( selected_country + " Excels in following Sports ")
    fig, ax = plt.subplots(figsize=(20,20))
    ax= sns.heatmap(pt,annot=True)
    st.pyplot(fig)
    fig.show()

    top = helper.countrywise_tip_10(df,selected_country)
    st.title("Top 10 atheletes of " + selected_country + " over the years")
    st.table(top)

if user_menu == "Athelete wise Analysis":
    st.sidebar.title("Athelete wise Analysis")
    athelete_df = df.drop_duplicates(subset=["Name","region"])
    st.title("Distribution of Age")

    x1 = athelete_df["Age"].dropna()
    x2= athelete_df[athelete_df["Medal"]=="Gold"]["Age"].dropna()
    x3 = athelete_df[athelete_df["Medal"]=="Silver"]["Age"].dropna()
    x4 = athelete_df[athelete_df["Medal"]=="Bronze"]["Age"].dropna()
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.kdeplot(x1, label="Overall Age Distribution", ax=ax)
    sns.kdeplot(x2, label="Gold Medalist", ax=ax)
    sns.kdeplot(x3, label="Silver Medalist", ax=ax)
    sns.kdeplot(x4, label="Bronze Medalist", ax=ax)

    ax.set_title("Distribution of Age")
    ax.set_xlabel("Age")
    ax.set_ylabel("Density")
    ax.legend()

    st.pyplot(fig)

    gold = df[df["Medal"] == "Gold"]
    famous_sports = sorted(gold["Sport"].unique())
    x = []
    name = []
    for sport in famous_sports:
        temp_df = athelete_df[athelete_df["Sport"] == sport]
        ages = temp_df[temp_df["Medal"] == "Gold"]["Age"].dropna()
        if len(ages) > 1 and ages.nunique() > 1:
            x.append(ages)
            name.append(sport)



    st.title("Distribution of Age of gold medalist in different sports")
    fig, ax = plt.subplots(figsize=(12, 6))
    for ages, sport in zip(x, name):
        sns.kdeplot(ages, label=sport, ax=ax)

    ax.set_xlabel("Age")
    ax.set_ylabel("Density")

    # Move the legend outside the plot so it doesn't cover the curves
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", ncol=2, fontsize="small")
    plt.tight_layout()

    st.pyplot(fig)


    st.title("Men vs women participation in olympics over the years")
    men_women = helper.men_vs_women(df)
    fig, ax = plt.subplots(figsize=(10, 6))
    fig = px.line(men_women, x="Year", y=["Male","Female"])
    st.plotly_chart(fig)
    fig.show()




