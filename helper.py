import pandas as pd
import numpy as np
def model_tally(df):
    medal_tally = df.drop_duplicates(subset=["Team", "NOC", "Games", "Year", "City", "Sport", "Event", "Medal"])
    medal_tally = medal_tally.groupby("region")[["Gold", "Silver", "Bronze"]].sum().sort_values("Gold",                                                                                     ascending=False).reset_index()
    medal_tally["Total"] = medal_tally["Gold"] + medal_tally["Silver"] + medal_tally["Bronze"]


    medal_tally["Gold"] = medal_tally["Gold"].astype(int)
    medal_tally["Silver"] = medal_tally["Silver"].astype(int)
    medal_tally["Bronze"] = medal_tally["Bronze"].astype(int)
    medal_tally["total"]= medal_tally["total"].astype(int)
    return medal_tally

def country_year_list(df):
    years = df["Year"].unique().tolist()
    years.sort()
    years.insert(0, "Overall")
    country = np.unique(df["region"].dropna().values).tolist()
    country.insert(0, "Overall")
    return years, country

def fetch_medal_tally(df,year,country):
    medal_df = df.drop_duplicates(subset=["Team", "NOC", "Games", "Year", "City", "Sport", "Event", "Medal"])
    flag =0
    if year =="Overall" and country =="Overall":
        temp_df = medal_df
    if year != "Overall" and country=="Overall":
        temp_df = medal_df[medal_df["Year"]==int(year)]
    if year =="Overall" and country != "Overall":
        flag = 1
        temp_df = medal_df[medal_df["region"]== country]
    if year !="Overall" and country != "Overall":
        temp_df = medal_df[(medal_df["Year"]== int(year)) & (medal_df["region"]==country)]

    if flag==1:
        x = temp_df.groupby("Year")[["Gold","Silver","Bronze"]].sum().sort_values("Year").reset_index()
        x["total"]= x["Gold"]+ x["Silver"]+ x["Bronze"]
    else:
        x = temp_df.groupby("region")[["Gold","Silver","Bronze"]].sum().sort_values("Gold",ascending=False).reset_index()
        x["total"]= x["Gold"]+ x["Silver"]+ x["Bronze"]
        x["Gold"] = x["Gold"].astype(int)
        x["Silver"] = x["Silver"].astype(int)
        x["Bronze"] = x["Bronze"].astype(int)
        x["total"] = x["total"].astype(int)
    return x
def participating_nations_over_time(df):
    nations_over_time = df.drop_duplicates(["region","Year"])["Year"].value_counts().reset_index().sort_values("Year")
    return nations_over_time

def Events_over_time(df,column):
    event_over_time = df.drop_duplicates(["Year","Event"])["Year"].value_counts().reset_index().sort_values("Year")
    return event_over_time
def Atheletes_over_time(df):
    atheletes_over_time = df.drop_duplicates(["Year","Name"])["Year"].value_counts().reset_index().sort_values("Year")
    return atheletes_over_time
def Most_sucessful_acros_sports(df,sport):
    temp_df= df.dropna(subset=["Medal"])
    if sport != "Overall":
        temp_df = temp_df[temp_df["Sport"]==sport]
    x = (temp_df["Name"].value_counts().reset_index().head(15).merge(df, on="Name",how ="left")[["Name","count","Sport","region"]].drop_duplicates("Name"))
    return x

def countrywise_medal_tally(df,country):
    temp_df= df.dropna(subset=["Medal"])
    temp_df = temp_df.drop_duplicates(subset= ["Team","NOC","Games","Year","City","Sport","Event","Medal"])
    new_df = temp_df[temp_df["region"] == country]
    final_df = new_df.groupby("Year").count()["Medal"].reset_index()
    return final_df

def country_event_heatmap(df,country):
    temp_df =df.dropna(subset=["Medal"])
    temp_df = temp_df.drop_duplicates(subset=["Team","NOC","Games","Year","City","Sport","Event","Medal"])
    new_df= temp_df[temp_df["region"] == country]
    final_df = new_df.pivot_table(index="Sport", columns="Year", values="Medal", aggfunc="count").fillna(0)
    return final_df

def countrywise_tip_10(df,country):
    temp_df = df.dropna(subset=["Medal"])
    temp_df = temp_df.drop_duplicates(subset=["Team", "NOC", "Games", "Year", "City", "Sport", "Event", "Medal"])
    new_df = temp_df[temp_df["region"] == country]
    x = temp_df["Name"].value_counts().head(10).reset_index().merge(df, on="Name", how="left")[
        ["Name", "count", "Sport"]].drop_duplicates()
    return x

def men_vs_women(df):
    athelete_df = df.drop_duplicates(subset=["Name", "region"])
    men = athelete_df[athelete_df["Sex"] == "M"].groupby("Year").count()["Name"].reset_index()
    women = athelete_df[athelete_df["Sex"] == "F"].groupby("Year").count()["Name"].reset_index()
    final = men.merge(women, on="Year", how="left")
    final.rename(columns={"Name_x": "Male", "Name_y": "Female"}, inplace=True)
    final.fillna(0, inplace=True)
    return final