# NBA TikTok Content Performance Analytics
# Analyzes post performance, engagement, and creator monetization.


from pathlib import Path
import pandas as pd
import sys
import matplotlib.pyplot as plt
from scipy import stats

def load_and_inspect(df): #gives file lines for sanity check that it loaded properly, pandas might have issue showing all in terminal, its a big excel file
  print("First 5 Rows")
  print(df.head()) #head() auto prints 5
  print("\nLast 5 Rows")
  print(df.tail()) #same thing here
  print(f"\nDimensions: {df.shape[0]} rows, {df.shape[1]} columns") #tells dimensions of df for user
  print("\nColumn Names:")
  print(df.columns.tolist()) #turns all column names into a list to help user
  print("\nData Types:")
  print(df.dtypes)


def clean_data(df):
    column = "Qualified Views (rounded)"

    original_values = df[column]

    # Identify values below 1,000
    below_threshold = (
        original_values.astype("string").str.strip() == "<1000"
    )

    # Convert qualified views to numeric
    converted_values = pd.to_numeric(
        original_values,
        errors="coerce"
    )

    # Identify unexpected conversion problems
    failed_conversions = (
        original_values.notna()
        & converted_values.isna()
        & ~below_threshold
    )

    df[column] = converted_values

    print("\nData cleaning complete.")
    print(f"Values below 1,000: {below_threshold.sum()}")
    print(f"Unexpected conversion problems: {failed_conversions.sum()}")

    if failed_conversions.any():
        print("Problematic values:")
        print(original_values[failed_conversions].unique())


def data_check(df): #checking data for nans missing rows ect. some values might not be needed and are ok with being nans, ie post url is dependent on if the user needs quick acsess to it and is ok with being nan
    user_continue = "" #used in loop later
    print("Missing Values Per Column:")
    missing_counts = df.isnull().sum() #Sums up amount of missing cells in each category
    print(missing_counts)
    print("\nDuplicate Rows:")
    duplicate_count = df.duplicated().sum() # same as before but for duplicate rows, this is just total for the whole df
    print(f"Number of duplicate rows: {duplicate_count}")

    if duplicate_count > 0 or missing_counts.sum() > 0: #loop checking if user knows about missing or unfilled values, can be overwritten if user understands that some nans dont matter
        print("Your data appears to either have duplicate rows or missing data! Double check it before continuing.\n (Note that some missing values may not affect later calculations)")
        while True:
            user_continue = input("Do you wish to continue? Y/N : ").strip().upper() #using user continue to run loop/if/elif/else
            if user_continue == "Y":
                break
            elif user_continue == "N":
                print("Ending program to allow for data fixing.")
                sys.exit() #lets user check spreadsheet for potential erros, IMPORTANT: we do not fix users errors ourselves or fill with 0s ect, this can skew results and this program is meant to be universal given that you adjust column headers and such to your own
            else:
                print("Please enter Y or N.")

def post_overview(df): #basic stats on spreadsheet using data science ||| From here on out each math calculation has a blank line after it so we could read and find our place better while bug fixing
    average_views = df["Total Views"].mean() #mean views
    print(f"Average views: {average_views:,.2f}")

    median_views = df["Total Views"].median()  #median views, self explanatory
    print(f"Median Views: {median_views:,.2f}")

    print("Top 5 most viewed posts:")
    top5_views = df.nlargest(5, "Total Views")[["Post Date","Total Views"]] #note that our data lacks URLs for some posts, this isnt a bug, just inconsistencies with our data. To help with readability, URL is dropped in favor for the row refrence which the user can use to find their personal link making the program universal
    print(top5_views)

    most_common_category = df["Content Category"].value_counts().idxmax() # gives index label instead of count for printing
    topcategory_post_count = df["Content Category"].value_counts().max() #gives actual total of posts inside of category
    print(f"Content Category with the most posts: '{most_common_category}' number of posts in category: '{topcategory_post_count}'\n")

def metrics(df): #deeper metrics about data
    rpm_col = "RPM ($ per 1,000 qualified views)"#helps with readability and typing whole name
    views_col = "Total Views" #consistency

    category_median_rpm = df.groupby("Content Category")[rpm_col].median() #finds median grouped by content categoy and using rpm as the numbers
    highest_median_rpm_category = category_median_rpm.idxmax() #same method as before using the idxmax to get the index name of the category
    highest_median_rpm_val = category_median_rpm.max() #same method as before using max to get actual count
    print(f"\nContent Category with the highest median RPM: {highest_median_rpm_category} (${highest_median_rpm_val:,.2f})") #prints it

    #gets very similar after here all just doing slightly different math. use comments above for refrence

    category_mean_rpm = df.groupby("Content Category")[rpm_col].mean()
    highest_mean_rpm_category = category_mean_rpm.idxmax()
    highest_mean_rpm_val = category_mean_rpm.max()
    print(f"Content Category with the highest mean RPM: {highest_mean_rpm_category} (${highest_mean_rpm_val:,.2f})")

    category_median_views = df.groupby("Content Category")[views_col].median()
    highest_median_views_category = category_median_views.idxmax()
    highest_median_views_val = category_median_views.max()
    print(f"Content Category with the highest median views: {highest_median_views_category} ({highest_median_views_val:,.2f})")

    category_mean_views = df.groupby("Content Category")[views_col].mean()
    highest_mean_views_category = category_mean_views.idxmax()
    highest_mean_views_val = category_mean_views.max()
    print(f"Content Category with the highest mean views: {highest_mean_views_category} ({highest_mean_views_val:,.2f})")

    ranked_categories = df.groupby("Content Category")["Total Views"].median().sort_values(ascending=False) #same idea, group by category, and find the median of total views in descending order
    print("Content Categories Ranked by Median Views (Highest to Lowest):")
    print(ranked_categories) #prints the ranked and sorted categories we just found in line 86

    views_threshold = 50000 #filters for finding top performers, change these values to suit what you think is a top performer for your page
    rpm_threshold = 2.00
    top_performing_df = df[(df[views_col] >= views_threshold) & (df[rpm_col] >= rpm_threshold)][["Post Date","Total Views","RPM ($ per 1,000 qualified views)"]] #top performers as its own df, filtered by certain column names for readability, terminal still struggles with long output
    print(f"Found {top_performing_df.shape[0]} top-performing posts (Views >= 50k and RPM >= $2.00):\n")
    print(top_performing_df) #prints df above see comment line 99

    category_counts = df["Content Category"].value_counts()

    print("\nNumber of Posts in Each Category:")
    print(category_counts)

def charts(df):
    #first chart is median views based off content category, seeing if a certain category outperforms others consistently
    median_views = df.groupby("Content Category")["Total Views"].median().sort_values(ascending=False) # sorts values of views within content category
    plt.bar(median_views.index, median_views.values, color = "blue") #bar chart is made up of the indexes and values of the found medians
    plt.title("Median Views by Content Category")  #chart descriptors and formatting
    plt.xlabel("Content Category")
    plt.ylabel("Median Views")
    plt.xticks(rotation=45, ha="right") #categories are long so this helps with readability
    plt.tight_layout()
    plt.savefig("chart1.png")
    plt.show()

    #second chart is a scatter plot of watch time vs total views and a best fit line. trying to see if there is correlation between how engaging the video is leading to people watching it all the way = more views
    regression = stats.linregress(df["Average Watch Time (seconds)"],df["Total Views"]) #getting regression statistics using scipy for watch time vs total views
    bestfit = regression.slope * df["Average Watch Time (seconds)"] + regression.intercept #making the best fit line using y = mx+b using specifically the slope and intercept i got from regression above
    plt.scatter(df["Average Watch Time (seconds)"],df["Total Views"],color="red") #scatter plot
    plt.plot(df["Average Watch Time (seconds)"], bestfit, color="orange", label = "Best fit line") # line plot over the scatter but using the best fit line y values, making the line plot the best fit line
    plt.title(f"Watch Time vs Total Views (r = {regression.rvalue:.2f})") #chart formatting
    plt.xlabel("Average Watch Time in seconds")
    plt.ylabel("Total Views")
    plt.legend()
    plt.tight_layout()
    plt.savefig("chart2.png")
    plt.show()

    #Finding engagement rate (interactions per view) by doing likes + comments+ shares + favorites and saves all divided by views
    df["Engagement Rate (%)"] = (df["Likes"] + df["Comments"] + df["Shares"] + df["Favorites / Saves"]) / df["Total Views"] * 100  #a nice metric we came up with that can see what % of your views are roughly interacting with your videos
    #finding median engagement rate by each category
    medians = df.groupby("Content Category")["Engagement Rate (%)"].median().sort_values(ascending=False) #getting medians like done previously
    plt.bar(medians.index , medians.values, color="orange") #bar chart using the medians indexes and values like above
    plt.title("Median Engagement Rate by Content Category") #chart formatting
    plt.xlabel("Content Category")
    plt.ylabel("Engagement rate (%)")
    plt.xticks(rotation = 45, ha="right") #same long category names
    plt.tight_layout()
    plt.savefig("chart3.png")
    plt.show()

def main():
    script_folder = Path(__file__).resolve().parent
    project_folder = script_folder.parent
    file_path = project_folder / "data" / "nba_tiktok_analytics_template_with_rewards.xlsx"

    try:
        df = pd.read_excel(file_path)
        clean_data(df)
    except FileNotFoundError:
        print(f"Could not find '{file_path}'. Make sure the Excel file is in the data folder.")
        sys.exit()

    assert not df.empty, "DataFrame is empty"

    print('Data loading and inspection ' + "=" * 20 + '\n')
    load_and_inspect(df)

    print('Checking and Cleaning ' + "=" * 20 + '\n')
    data_check(df)

    print('Performance Overview ' + "=" * 20 + '\n')
    post_overview(df)

    print('Post Metrics ' + "=" * 20 + '\n')
    metrics(df)

    print('Graphical Insights' + '=' * 20 + '\n')
    charts(df)


if __name__ == '__main__':
    main()
