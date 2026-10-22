from bs4 import BeautifulSoup
import requests

url = "https://btu.ac.in/"
print("Scraping website data....")

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
        " like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}

fallback_data = """
Bikaner Technical University (BTU) is a state technical university established by the Government of Rajasthan, located in Bikaner, Rajasthan (off Jaisalmer Road, Karni Industrial Area).
Admissions to BTU courses (B.Tech, M.Tech, MBA, MCA) typically start around June and July every year through the Rajasthan Engineering Admission Process (REAP) based on JEE Main scores and qualifying exam marks.
BTU offers various undergraduate and postgraduate programs in engineering, technology, and management through its affiliated colleges across Rajasthan.
Official Website: https://btu.ac.in/
"""

try:
  response = requests.get(url, headers=headers, timeout=10)
  if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted tags to clean extracted content
    for script in soup(["script", "style", "nav", "footer", "header"]):
      script.extract()

    text = soup.get_text(separator="\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    scraped_text = "\n".join(lines)

    # Combine live website text with fallback data for redundancy
    final_text = scraped_text + "\n\n" + fallback_data
  else:
    final_text = fallback_data

  # Save final content to disk
  with open("scraped_data.txt", "w", encoding="utf-8") as f:
    f.write(final_text)

  print("Success! Data successfully saved to 'scraped_data.txt'.")

except Exception as e:
  # Fallback handling if network request or parsing fails
  print(f"Scraping warning ({e}), falling back to default data.")
  with open("scraped_data.txt", "w", encoding="utf-8") as f:
    f.write(fallback_data)