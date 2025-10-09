responce.text vs responce.content

| Attribute          | What it returns                    | When to use|
| `response.text`    | Decoded Unicode string of the HTML | Most scraping with BeautifulSoup|
| `response.content` | Raw bytes (binary)| When you want **images, PDFs, or control encoding manually** |

.get() vs .find()

wf:
scrape => clean => llm enhanced => add default => gen csv
