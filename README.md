# Book Genre Project

This project shows a small end-to-end data pipeline we built in class.

### Steps

1. **Setup**  
   - Used a virtual environment and saved dependencies in `requirements.txt`.

2. **Data Ingestion**  
   - Downloaded raw HTML pages with `requests` and stored them in `data/raw/`.

3. **Scraping**  
   - Extracted book titles using BeautifulSoup and saved them in `data/processed/books.csv`.

4. **Cleaning & Storage**  
   - Cleaned text (lowercase, strip spaces).  
   - Saved the clean data to `data/books.db` (SQLite).

5. **Classification**  
   - Vectorized the titles with TF-IDF.  
   - Trained a logistic regression model.  
   - Accuracy results are saved in `logs/metrics.csv`.

6. **Automation**  
   - Used a Makefile with commands:  
     - `make get-data`  
     - `make scrape`  
     - `make clean`  
     - `make train`  
     - `make all`

---

### Results
- Accuracy ended up around 1.0 on the full dataset.  
- The whole pipeline can be reproduced with:

```bash
make all

