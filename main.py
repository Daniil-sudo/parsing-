import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

#  Ключевые слова (регистр не важен)
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Адрес страницы со свежими статьями
URL = "https://habr.com/ru/articles/"

def fetch_articles(url):
    """Загружает HTML-страницу и возвращает список статей"""
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    return soup.select("article.tm-articles-list__item")

def extract_preview(article):
    """Достаёт дату, заголовок, ссылку и развёрнутое превью"""
    # Заголовок + ссылка
    title_tag = article.select_one("h2 a.tm-title__link")
    title = title_tag.get_text(strip=True) if title_tag else "Без заголовка"
    link = urljoin(URL, title_tag["href"]) if title_tag else "#"

    # Дата
    date_tag = article.select_one("time")
    if date_tag and date_tag.has_attr("datetime"):
        date = date_tag["datetime"]
    elif date_tag:
        date = date_tag.get_text(strip=True)
    else:
        date = "Без даты"

    #  Превью ( текст анонса статьи)
    preview_tag = article.select_one("div.article-formatted-body")
    preview = preview_tag.get_text(" ", strip=True) if preview_tag else ""

    # Текст для поиска по ключевым словам
    full_text = f"{title} {preview}".lower()

    return date, title, link, preview, full_text

def main():
    articles = fetch_articles(URL)
    for article in articles:
        date, title, link, preview, full_text = extract_preview(article)

        if any(keyword.lower() in full_text for keyword in KEYWORDS):
            print(f"{date} – {title} – {link}")
            if preview:
                print(f"Превью: {preview}\n")

if __name__ == "__main__":
    main()
