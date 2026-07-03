# Book Scraper & Analytics Pipeline

## What this project does
Automated web scraping pipeline that extracts 1,000 book records from books.toscrape.com across 50 pages, cleans the data using Pandas, and saves it to CSV for analysis.

## Tools used
- Python (requests, BeautifulSoup, Pandas)
- Git

## Data collected
- Book title
- Price (£)
- Star rating (text + numeric)

## Key findings
- Total books scraped: 1,000
- Price range: £10 – £60
- Rating distribution: spread across One to Five stars

## How to run
1. Install dependencies: pip install requests beautifulsoup4 lxml pandas
2. Run: python scraper.py
3. Output: books_data.csv appears in the same folder

## Output sample
| Title | Price | Rating |
|-------|-------|--------|
| A Light in the Attic | 51.77 | Three |
| Tipping the Velvet | 53.74 | One |