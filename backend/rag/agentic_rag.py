from services.llm import generate_fast
from services.memory import get_history
from rag.simple_rag import ask_simple_rag
from rag.mysql_rag import ask_mysql_rag
from rag.pdf_rag import ask_pdf_rag


def agentic_rag(question, user_id):

    q = question.lower()

    # RULE-BASED SAFETY (very important because we are using very small model llama:3.2:1b)
    if any(word in q for word in ["order", "orders", "customer", "sale", "sales", "price"]):
        decision = "mysql"
    else:
        # LLM ROUTER
        decision = generate_fast(f"""
You are a smart classifier.

mysql → questions about:
- counting data
- totals
- database records
- orders, customers, sales

pdf → documents/files

simple → general knowledge

Return ONLY one word.

Question:
{question}
""").strip().lower()

    # memory
    history = get_history(user_id)

    if "mysql" in decision:
        result = ask_mysql_rag(question)

    elif "pdf" in decision:
        result = ask_pdf_rag(question)

    else:
        result = ask_simple_rag(question)

    return {
        "data": result,
        "history": history
    }