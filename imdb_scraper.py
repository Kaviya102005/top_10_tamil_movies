from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# IMDb Search - Tamil Movies (2000-2001)
driver.get("https://www.imdb.com/search/title/?title_type=feature&release_date=2000-01-01,2001-12-31&languages=ta")
time.sleep(5)

movies = driver.find_elements(
    "xpath",
    "//li[contains(@class,'ipc-metadata-list-summary-item')]"
)

print("Movies Found:", len(movies))

data = []

# Top 10 movies only
for movie in movies[:10]:
    try:
        lines = movie.text.split("\n")

        title = ""
        year = ""
        rating = ""

        for line in lines:
            # Movie title
            if "." in line and len(title) == 0:
                title = line.split(". ", 1)[1] if ". " in line else line

            # Release year
            if line[:4].isdigit():
                year = line[:4]

            # IMDb Rating
            try:
                value = float(line)
                if value <= 10:
                    rating = line
            except:
                pass

        data.append([title, year, rating])

    except:
        pass

df = pd.DataFrame(
    data,
    columns=["Movie Name", "Year", "IMDb Rating"]
)

df.to_csv("Tamil_Top10_Movies.csv", index=False)

print(df)
print("Total Movies Scraped:", len(data))
print("Data Saved Successfully!")

driver.quit()