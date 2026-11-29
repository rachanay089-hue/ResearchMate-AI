
from typing import Dict, List, Optional


class FactChecker:
    """
    Evidence-based research claim verification.
    """

    VALID_VERDICTS = {
        "SUPPORTED",
        "CONTRADICTED",
        "UNVERIFIED",
        "REQUIRES_REVIEW"
    }

    def check_claim(
        self,
        claim: str,
        evidence: List[Dict],
        assessment: Optional[Dict] = None,
        min_similarity: float = 0.25
    ) -> Dict:

        if not claim or not claim.strip():
            raise ValueError("Claim cannot be empty.")

        if min_similarity < 0:
            raise ValueError("Minimum similarity cannot be negative.")

        if not evidence:
            return self._result(
                claim,
                "UNVERIFIED",
                "No research evidence was provided.",
                []
            )

        relevant_evidence = [
            item for item in evidence
            if item.get("similarity", 0) >= min_similarity
            and item.get("text")
        ]

        if not relevant_evidence:
            return self._result(
                claim,
                "UNVERIFIED",
                "No sufficiently relevant evidence was found.",
                []
            )

        # No LLM assessment: never guess the verdict.
        if assessment is None:
            return self._result(
                claim,
                "REQUIRES_REVIEW",
                "Relevant evidence was retrieved, but "
                "factual reasoning is not yet available.",
                relevant_evidence
            )

        verdict = assessment.get("verdict", "REQUIRES_REVIEW")

        if verdict not in self.VALID_VERDICTS:
            verdict = "REQUIRES_REVIEW"

        # Verify that the model references valid evidence.
        evidence_indices = assessment.get(
            "evidence_indices", []
        )

        valid_indices = [
            index for index in evidence_indices
            if isinstance(index, int)
            and not isinstance(index, bool)
            and 0 <= index < len(relevant_evidence)
        ]

        if (
            verdict in {"SUPPORTED", "CONTRADICTED"}
            and not valid_indices
        ):
            verdict = "REQUIRES_REVIEW"

        cited_evidence = [
            relevant_evidence[index]
            for index in valid_indices
        ]

        return self._result(
            claim,
            verdict,
            assessment.get(
                "reason",
                "Assessment requires further review."
            ),
            cited_evidence
        )

    @staticmethod
    def _result(claim, verdict, reason, evidence):

        return {
            "claim": claim,
            "verdict": verdict,
            "reason": reason,
            "evidence": [
                {
                    "page": item.get("page"),
                    "text": item.get("text"),
                    "similarity": item.get("similarity")
                }
                for item in evidence
            ]
        }


if __name__ == "__main__":

    checker = FactChecker()

    sample_evidence = [
        {
            "page": 3,
            "text": (
                "The Transformer follows an architecture "
                "based on stacked self-attention and "
                "point-wise fully connected layers."
            ),
            "similarity": 0.85
        }
    ]

    claim = (
        "The Transformer uses self-attention "
        "and feed-forward layers."
    )

    result = checker.check_claim(
        claim,
        sample_evidence
    )

    print("\nFACT-CHECKING RESULT")
    print("=" * 50)
    print("Claim:", result["claim"])
    print("Verdict:", result["verdict"])
    print("Reason:", result["reason"])

    for item in result["evidence"]:
        print("\nEvidence page:", item["page"])
        print("Similarity:", item["similarity"])
        print("Text:", item["text"])
