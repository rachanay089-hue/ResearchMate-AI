
import requests
import xml.etree.ElementTree as ET
from typing import List, Dict
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class ResearchAgent:
    """Searches arXiv for academic research papers."""

    def __init__(self):
        self.api_url = "https://export.arxiv.org/api/query"

        self.session = requests.Session()

        retry_strategy = Retry(
            total=3,
            backoff_factor=2,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"]
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)

        self.session.mount("https://", adapter)

    def search_papers(
        self,
        topic: str,
        max_results: int = 5
    ) -> List[Dict]:

        if not topic.strip():
            raise ValueError("Research topic cannot be empty.")

        params = {
            "search_query": f"all:{topic}",
            "start": 0,
            "max_results": max_results,
            "sortBy": "relevance",
            "sortOrder": "descending"
        }

        try:
            response = self.session.get(
                self.api_url,
                params=params,
                timeout=(10, 60)
            )

            response.raise_for_status()

        except requests.RequestException as error:
            print(f"Research API error: {error}")
            print("Check your internet connection and try again.")
            return []

        root = ET.fromstring(response.content)

        namespace = {
            "atom": "http://www.w3.org/2005/Atom"
        }

        papers = []

        for entry in root.findall("atom:entry", namespace):

            title = entry.findtext(
                "atom:title",
                default="",
                namespaces=namespace
            ).strip()

            abstract = entry.findtext(
                "atom:summary",
                default="",
                namespaces=namespace
            ).strip()

            published = entry.findtext(
                "atom:published",
                default="",
                namespaces=namespace
            )

            authors = [
                author.findtext(
                    "atom:name",
                    default="",
                    namespaces=namespace
                )
                for author in entry.findall(
                    "atom:author",
                    namespace
                )
            ]

            link = entry.find("atom:id", namespace)

            paper_url = link.text if link is not None else ""

            papers.append({
                "title": title,
                "authors": authors,
                "abstract": abstract,
                "published": published,
                "url": paper_url
            })

        return papers


if __name__ == "__main__":

    agent = ResearchAgent()

    topic = input("Enter research topic: ")

    results = agent.search_papers(topic, max_results=5)

    print(f"\nFound {len(results)} research papers.\n")

    for index, paper in enumerate(results, start=1):

        print("\n" + "=" * 60)
        print(f"PAPER {index}")
        print("=" * 60)

        print("Title:", paper["title"])
        print("Authors:", ", ".join(paper["authors"]))
        print("Published:", paper["published"])
        print("Abstract:", paper["abstract"])
        print("URL:", paper["url"])
