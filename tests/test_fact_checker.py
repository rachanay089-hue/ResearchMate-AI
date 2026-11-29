
from rag.knowledge_agent import KnowledgeAgent
from agents.fact_checker import FactChecker


def main():

    print("Loading ResearchMate AI...")

    # Initialize Knowledge Agent
    knowledge_agent = KnowledgeAgent()

    # Load research paper
    pdf_path = "data/attention.pdf"
    document = knowledge_agent.extract_text(pdf_path)

    print("\nPDF loaded:", document["file_name"])

    # Build FAISS index
    total_chunks = knowledge_agent.build_index(
        document["pages"]
    )

    print("Indexed chunks:", total_chunks)

    # Research claim
    claim = (
        "The Transformer uses self-attention "
        "and feed-forward neural network layers."
    )

    print("\nClaim:", claim)

    # Retrieve relevant evidence
    evidence = knowledge_agent.search(
        claim,
        top_k=3
    )

    # Fact checking
    checker = FactChecker()

    result = checker.check_claim(
        claim,
        evidence
    )

    # Display results
    print("\nFACT-CHECKING REPORT")
    print("=" * 55)

    print("Claim:", result["claim"])
    print("Verdict:", result["verdict"])
    print("Reason:", result["reason"])

    print("\nRETRIEVED EVIDENCE")

    for item in result["evidence"]:
        print("\nPage:", item["page"])
        print("Similarity:", round(item["similarity"], 4))
        print("Text:", item["text"])


if __name__ == "__main__":
    main()
