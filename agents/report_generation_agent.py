
from typing import Dict, List
from datetime import datetime


class ReportGenerationAgent:
    """
    Generates structured research reports using collected evidence.
    """

    def generate_report(
        self,
        topic: str,
        papers: List[Dict],
        fact_checks: List[Dict] = None,
        evidence: List[Dict] = None
    ) -> Dict:

        if not topic or not topic.strip():
            raise ValueError("Research topic cannot be empty.")

        if not papers:
            raise ValueError("At least one paper is required.")

        fact_checks = fact_checks or []
        evidence = evidence or []

        report = {
            "title": f"Research Report: {topic}",
            "generated_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "topic": topic,
            "total_papers": len(papers),
            "papers": [],
            "fact_checks": [],
            "evidence": [],
            "summary": (
                f"This report contains information from "
                f"{len(papers)} research papers about {topic}."
            )
        }

        for paper in papers:
            report["papers"].append({
                "title": paper.get("title", "Unknown title"),
                "authors": paper.get("authors", []),
                "abstract": paper.get("abstract", ""),
                "url": paper.get("url", "")
            })

        for check in fact_checks:
            report["fact_checks"].append({
                "claim": check.get("claim", ""),
                "verdict": check.get("verdict", "UNVERIFIED"),
                "reason": check.get("reason", "")
            })

        for item in evidence:
            report["evidence"].append({
                "page": item.get("page"),
                "text": item.get("text", ""),
                "similarity": item.get("similarity")
            })

        return report

    @staticmethod
    def display_report(report: Dict):

        print("\n" + "=" * 65)
        print(report["title"].upper())
        print("=" * 65)

        print("\nGenerated:", report["generated_at"])
        print("Topic:", report["topic"])
        print("Total papers:", report["total_papers"])

        print("\nSUMMARY")
        print("-" * 65)
        print(report["summary"])

        print("\nRESEARCH PAPERS")
        print("-" * 65)

        for number, paper in enumerate(
            report["papers"], start=1
        ):
            print(f"\n{number}. {paper['title']}")
            print("Abstract:", paper["abstract"][:300])

            if paper["url"]:
                print("URL:", paper["url"])

        print("\nFACT-CHECKING RESULTS")
        print("-" * 65)

        if not report["fact_checks"]:
            print("No fact-checking results provided.")

        for check in report["fact_checks"]:
            print("\nClaim:", check["claim"])
            print("Verdict:", check["verdict"])
            print("Reason:", check["reason"])

        print("\nSUPPORTING EVIDENCE")
        print("-" * 65)

        if not report["evidence"]:
            print("No supporting evidence provided.")

        for item in report["evidence"]:
            print(
                f"\nPage {item['page']} | "
                f"Similarity: {item['similarity']}"
            )
            print("Text:", item["text"][:300])

        print("\n" + "=" * 65)
        print("END OF REPORT")
        print("=" * 65)


if __name__ == "__main__":

    agent = ReportGenerationAgent()

    sample_papers = [
        {
            "title": "Attention Is All You Need",
            "authors": ["Ashish Vaswani et al."],
            "abstract": (
                "The Transformer architecture relies on "
                "attention mechanisms."
            ),
            "url": "https://arxiv.org/abs/1706.03762"
        },
        {
            "title": "BERT: Pre-training of Deep Bidirectional Transformers",
            "authors": ["Jacob Devlin et al."],
            "abstract": (
                "BERT uses bidirectional Transformer encoders "
                "for language representation."
            ),
            "url": ""
        }
    ]

    sample_checks = [
        {
            "claim": "The Transformer uses self-attention.",
            "verdict": "REQUIRES_REVIEW",
            "reason": "Evidence retrieved; reasoning needs verification."
        }
    ]

    sample_evidence = [
        {
            "page": 3,
            "text": (
                "The Transformer follows an architecture "
                "based on stacked self-attention layers."
            ),
            "similarity": 0.85
        }
    ]

    report = agent.generate_report(
        topic="Transformer Architecture",
        papers=sample_papers,
        fact_checks=sample_checks,
        evidence=sample_evidence
    )

    agent.display_report(report)
