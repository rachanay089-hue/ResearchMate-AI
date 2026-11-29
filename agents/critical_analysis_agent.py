
from typing import Dict, List


class CriticalAnalysisAgent:
    """
    Analyzes research papers and compares their findings.
    """

    def analyze_paper(self, paper: Dict) -> Dict:

        required_fields = ["title", "abstract"]

        for field in required_fields:
            if not paper.get(field):
                raise ValueError(
                    f"Paper is missing required field: {field}"
                )

        return {
            "title": paper["title"],
            "abstract": paper["abstract"],
            "analysis_status": "READY_FOR_ANALYSIS",
            "message": (
                "Paper information collected successfully. "
                "LLM-based critical analysis can be added "
                "when the reasoning model is available."
            )
        }

    def compare_papers(
        self,
        papers: List[Dict]
    ) -> Dict:

        if len(papers) < 2:
            raise ValueError(
                "At least two papers are required for comparison."
            )

        analyzed_papers = []

        for paper in papers:
            analyzed_papers.append(
                self.analyze_paper(paper)
            )

        return {
            "total_papers": len(analyzed_papers),
            "papers": analyzed_papers,
            "comparison_status": "READY_FOR_ANALYSIS",
            "message": (
                "Paper metadata collected successfully. "
                "Actual similarities, contradictions and "
                "research gaps require evidence-based reasoning."
            )
        }


if __name__ == "__main__":

    agent = CriticalAnalysisAgent()

    paper_one = {
        "title": "Attention Is All You Need",
        "abstract": (
            "The Transformer is based entirely on "
            "attention mechanisms."
        )
    }

    paper_two = {
        "title": "BERT: Pre-training of Deep Bidirectional Transformers",
        "abstract": (
            "BERT uses bidirectional Transformer encoders "
            "for language representation."
        )
    }

    result = agent.compare_papers(
        [paper_one, paper_two]
    )

    print("\nCRITICAL ANALYSIS REPORT")
    print("=" * 55)

    print("Total papers:", result["total_papers"])

    for number, paper in enumerate(
        result["papers"], start=1
    ):
        print(f"\nPaper {number}: {paper['title']}")
        print("Status:", paper["analysis_status"])

    print("\nComparison status:",
          result["comparison_status"])

    print("Message:", result["message"])
