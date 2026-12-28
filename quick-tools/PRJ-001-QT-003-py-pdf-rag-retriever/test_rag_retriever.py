from pathlib import Path

from rag_pipeline import HybridRuleRetriever

DOCS_DIR = Path(__file__).parent / "rules_docs"


# --- PARTE B: PIPELINE RAG DE PDFs DE REGRAS ESTADUAIS ---

def test_chunker_loads_all_state_articles_with_metadata():
    retriever = HybridRuleRetriever.from_directory(DOCS_DIR)
    states = {c.state for c in retriever.chunks}

    assert states == {"SP", "RJ", "MG"}
    assert len(retriever.chunks) == 8
    assert all(c.version == "v2026.1" for c in retriever.chunks)


def test_retriever_returns_sp_flood_rule_with_exact_citation():
    retriever = HybridRuleRetriever.from_directory(DOCS_DIR)
    res = retriever.search("cobertura de alagamento e enchente em vias publicas", state="SP")

    assert res.abstained is False
    assert len(res.hits) >= 1
    assert res.hits[0].citation == "[Regra SP · Art. 4.2 · v2026.1]"
    assert res.hits[0].chunk.page == 7


def test_retriever_isolates_state_filter_rj_vs_mg():
    retriever = HybridRuleRetriever.from_directory(DOCS_DIR)
    res_rj = retriever.search("prazo de vistoria e boletim de ocorrencia roubo", state="RJ")
    res_mg = retriever.search("prazo de vistoria interior video", state="MG")

    assert res_rj.abstained is False
    assert res_rj.hits[0].citation == "[Regra RJ · Art. 2.1 · v2026.1]"
    assert res_mg.abstained is False
    assert res_mg.hits[0].citation == "[Regra MG · Art. 1.4 · v2026.1]"


def test_retriever_abstains_when_question_is_out_of_scope():
    retriever = HybridRuleRetriever.from_directory(DOCS_DIR)
    res = retriever.search("como emitir segunda via de boleto bancario automatico", state="SP")

    assert res.abstained is True
    assert res.hits == []
    assert res.reason is not None
