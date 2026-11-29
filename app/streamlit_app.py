
import streamlit as st
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from workflow.research_workflow import ResearchWorkflow
from rag.knowledge_agent import KnowledgeAgent


st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #4A90E2;
}
.subtitle {
    font-size: 18px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)


# Initialize session state
if "knowledge_agent" not in st.session_state:
    st.session_state.knowledge_agent = None

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None


@st.cache_resource
def load_workflow():
    return ResearchWorkflow()


# Header
st.markdown(
    '<div class="main-title">📚 ResearchMate AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your AI-powered academic research assistant'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
with st.sidebar:

    st.title("About ResearchMate AI")

    st.write(
        "An intelligent multi-agent academic research assistant."
    )

    st.subheader("Available Agents")

    st.write("🔍 Research Agent")
    st.write("📄 Knowledge Agent")
    st.write("🛡️ Fact-Checking Agent")
    st.write("🧠 Critical Analysis Agent")
    st.write("📊 Report Generation Agent")

    st.divider()

    st.caption(
        "Built with Python, LangGraph, FAISS and Streamlit"
    )


# Main navigation
research_tab, pdf_tab = st.tabs([
    "🔍 Research Discovery",
    "📄 PDF Research Assistant"
])


# -----------------------------------------
# TAB 1: RESEARCH DISCOVERY
# -----------------------------------------

with research_tab:

    st.header("Research Workspace")

    st.write(
        "Discover academic papers and generate research reports."
    )

    topic = st.text_input(
        "Research Topic",
        placeholder="Example: Machine Learning, NLP, Deep Learning"
    )

    max_results = st.slider(
        "Maximum number of research papers",
        min_value=1,
        max_value=10,
        value=5
    )

    if st.button(
        "🚀 Start Research",
        type="primary"
    ):

        if not topic.strip():

            st.warning("Please enter a research topic.")

        else:

            try:

                with st.spinner("Searching academic papers..."):

                    workflow = load_workflow()

                    result = workflow.workflow.invoke({
                        "topic": topic.strip(),
                        "max_results": max_results
                    })

                if result.get("error"):

                    st.error(result["error"])

                else:

                    st.success("Research completed successfully!")

                    report = result["report"]

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Research Papers",
                        report["total_papers"]
                    )

                    col2.metric(
                        "Research Topic",
                        report["topic"]
                    )

                    st.subheader("📚 Research Papers")

                    for index, paper in enumerate(
                        report["papers"], start=1
                    ):

                        with st.expander(
                            f"{index}. {paper['title']}"
                        ):

                            st.write(paper.get("abstract", ""))

                            if paper.get("url"):
                                st.markdown(
                                    f"[Read Paper]({paper['url']})"
                                )

                    st.subheader("📊 Research Summary")

                    st.write(report["summary"])

                    report_text = (
                        f"RESEARCHMATE AI REPORT\n"
                        f"Topic: {report['topic']}\n"
                        f"Total Papers: {report['total_papers']}\n\n"
                        f"{report['summary']}\n\n"
                    )

                    for index, paper in enumerate(
                        report["papers"], start=1
                    ):

                        report_text += (
                            f"{index}. {paper['title']}\n"
                            f"{paper.get('abstract', '')}\n"
                            f"URL: {paper.get('url', '')}\n\n"
                        )

                    st.download_button(
                        "📥 Download Research Report",
                        data=report_text,
                        file_name="researchmate_report.txt",
                        mime="text/plain"
                    )

            except Exception as error:

                st.error(
                    f"{type(error).__name__}: {error}"
                )


# -----------------------------------------
# TAB 2: PDF RESEARCH ASSISTANT
# -----------------------------------------

with pdf_tab:

    st.header("PDF Research Assistant")

    st.write(
        "Upload a research paper and ask questions "
        "using semantic search."
    )

    uploaded_file = st.file_uploader(
        "Upload your research paper",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.info(
            f"Selected PDF: {uploaded_file.name}"
        )

        if st.button(
            "📄 Process Research Paper",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Extracting text and generating embeddings..."
                ):

                    # Save uploaded PDF temporarily
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temporary_file:

                        temporary_file.write(
                            uploaded_file.getvalue()
                        )

                        pdf_path = temporary_file.name

                    # Create knowledge agent
                    agent = KnowledgeAgent()

                    # Extract PDF text
                    document = agent.extract_text(pdf_path)

                    # Build FAISS index
                    total_chunks = agent.build_index(
                        document["pages"]
                    )

                    # Store agent in session state
                    st.session_state.knowledge_agent = agent

                    st.session_state.pdf_name = uploaded_file.name

                    st.success(
                        "PDF processed successfully!"
                    )

                    st.write(
                        "**Pages containing text:**",
                        document["total_pages"]
                    )

                    st.write(
                        "**Indexed chunks:**",
                        total_chunks
                    )

            except Exception as error:

                st.error(
                    f"{type(error).__name__}: {error}"
                )

    # Question answering section
    if st.session_state.knowledge_agent is not None:

        st.divider()

        st.subheader("💬 Ask Questions About Your Paper")

        st.caption(
            f"Currently loaded: {st.session_state.pdf_name}"
        )

        question = st.text_input(
            "Enter your research question",
            placeholder="Example: What is the Transformer architecture?"
        )

        top_k = st.slider(
            "Number of relevant passages",
            min_value=1,
            max_value=10,
            value=3
        )

        if st.button("🔎 Search Research Paper"):

            if not question.strip():

                st.warning("Please enter a question.")

            else:

                try:

                    with st.spinner(
                        "Searching relevant research passages..."
                    ):

                        results = (
                            st.session_state.knowledge_agent.search(
                                question,
                                top_k=top_k
                            )
                        )

                    st.subheader(
                        "MOST RELEVANT RESEARCH PASSAGES"
                    )

                    if not results:

                        st.warning(
                            "No relevant passages were found."
                        )

                    for index, result in enumerate(
                        results, start=1
                    ):

                        with st.expander(
                            f"Result {index} | Page {result['page']}"
                        ):

                            st.write(
                                "**Similarity Score:**",
                                round(result["similarity"], 4)
                            )

                            st.write(result["text"])

                except Exception as error:

                    st.error(
                        f"{type(error).__name__}: {error}"
                    )


# Footer
st.divider()

st.caption(
    "ResearchMate AI | Multi-Agent Academic Research Assistant"
)
