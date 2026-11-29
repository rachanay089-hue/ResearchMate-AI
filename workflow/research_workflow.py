from typing import TypedDict, List, Dict

from langgraph.graph import StateGraph, START, END

from agents.research_agent import ResearchAgent
from agents.report_generation_agent import ReportGenerationAgent


class ResearchState(TypedDict, total=False):
    topic: str
    max_results: int
    papers: List[Dict]
    report: Dict
    error: str


class ResearchWorkflow:

    def __init__(self):

        self.research_agent = ResearchAgent()
        self.report_agent = ReportGenerationAgent()

        self.workflow = self._build_workflow()

    def research_node(self, state: ResearchState):

        print("\n[Research Agent] Searching for papers...")

        try:
            papers = self.research_agent.search_papers(
                state["topic"],
                max_results=state.get("max_results", 5)
            )

            return {"papers": papers}

        except Exception as error:
            return {"error": str(error)}

    def report_node(self, state: ResearchState):

        print("\n[Report Agent] Generating report...")

        report = self.report_agent.generate_report(
            topic=state["topic"],
            papers=state["papers"]
        )

        return {"report": report}

    def _build_workflow(self):

        builder = StateGraph(ResearchState)

        builder.add_node("research", self.research_node)
        builder.add_node("report", self.report_node)

        builder.add_edge(START, "research")
        builder.add_conditional_edges(
            "research",
            lambda state: "report" if not state.get("error") else "end",
            {
                "report": "report",
                "end": END
            }
        )
        builder.add_edge("report", END)

        return builder.compile()

    def run(self, topic: str, max_results: int = 5):

        if not topic or not topic.strip():
            raise ValueError("Research topic cannot be empty.")

        if not 1 <= max_results <= 10:
            raise ValueError("max_results must be between 1 and 10.")

        print("\nStarting ResearchMate AI...")
        print("=" * 55)

        result = self.workflow.invoke({
            "topic": topic,
            "max_results": max_results
        })

        if result.get("error"):
            print("\nWorkflow failed:", result["error"])
            return result

        print("\nWorkflow completed successfully!")

        self.report_agent.display_report(result["report"])

        return result


if __name__ == "__main__":

    app = ResearchWorkflow()

    topic = input("\nEnter your research topic: ")

    try:
        app.run(topic, max_results=5)

    except Exception as error:
        print("\nWorkflow error:")
        print(type(error).__name__, error)