# NBA TikTok Content Performance Analytics

## Project Overview

This project analyzes 93 posts from my NBA-focused TikTok account to explore the relationship between content type, audience engagement, video performance, and creator monetization.

Using Python, I cleaned and analyzed post-level data, calculated performance metrics, compared results across content categories, and created visualizations to identify patterns in content performance.

## Tools & Technologies

- Python
- Pandas
- Matplotlib
- SciPy
- Excel

## Project Structure

- `data/` – Original dataset containing 93 TikTok posts
- `notebooks/` – Python analysis script
- `visualizations/` – Charts created during the analysis
- `requirements.txt` – Required Python libraries
- `.gitignore` – Files excluded from version control

## Analysis & Methodology

The project includes:

- Data loading, inspection, and cleaning
- Missing-value and duplicate checks
- Average and median views
- Top-performing post identification
- Performance comparisons across content categories
- Median and mean RPM comparisons
- Interactions per view calculations
- Correlation and linear regression analysis examining average watch time and total views

## Key Findings

- The dataset contains 93 posts across eight content categories.
- Debate / Opinion was the most frequently published category, with 40 posts.
- Game Reaction had the highest median RPM at $2.12.
- Ranking / List had the highest median views at 208,900, but this category contained only one post.
- Eleven posts reached at least 50,000 views and an RPM of at least $2.00.

These findings describe this sample of posts and should not be interpreted as guaranteed results for future content.

## Visualizations

### Median Views by Content Category

![Median Views by Content Category](visualizations/chart1.png)

### Average Watch Time vs. Total Views

![Average Watch Time vs. Total Views](visualizations/chart2.png)

### Median Interactions per View by Content Category

![Median Interactions per View by Content Category](visualizations/chart3.png)

## Running the Project

1. Download or clone this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Run the Python script from the project directory:

   `python notebooks/tiktok_analytics.py`

4. Make sure the Excel dataset is located in the `data/` folder and that the file path in the script matches its location.

## Purpose

This project was developed to apply Python and data analytics skills to a real-world sports content dataset. It combines my experience creating and monetizing NBA content with my interest in sports analytics and data-driven decision-making.
