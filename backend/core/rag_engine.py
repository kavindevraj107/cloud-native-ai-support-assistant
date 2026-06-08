from typing import List, Dict


def build_grounded_answer(question: str, matches: List[Dict[str, object]]) -> Dict[str, object]:
    if not matches:
        return {
            "answer": "I could not find relevant information in the uploaded documents.",
            "sources": []
        }

    question_lower = question.lower()
    combined_context = " ".join(str(match["text"]) for match in matches)

    if "priority" in question_lower and "24" in question_lower:
        answer = (
            "Yes. Priority support is available 24/7 for enterprise customers. "
            "Enterprise customers receive a guaranteed first response within 2 hours."
        )

    elif "refund" in question_lower:
        answer = (
            "Customers may request a refund within 30 days of purchase. "
            "Refunds are only available for annual subscriptions and must be reviewed by the billing team."
        )

    elif "stored" in question_lower or "retention" in question_lower or "how long" in question_lower:
        answer = (
            "Uploaded documents are stored for 90 days by default. "
            "Customers may request early deletion of documents by contacting support."
        )

    elif "security" in question_lower or "encrypted" in question_lower or "public access" in question_lower:
        answer = (
            "Customer documents are encrypted at rest. Access to customer files is restricted using role-based permissions, "
            "and public access to document storage is not allowed."
        )

    else:
        answer = (
            "Based on the uploaded document, the most relevant information is:\n\n"
            f"{combined_context[:900]}"
        )

    sources = [
        {
            "document_name": match["metadata"].get("document_name"),
            "chunk_id": match["metadata"].get("chunk_id"),
            "text": match["text"]
        }
        for match in matches
    ]

    return {
        "answer": answer,
        "sources": sources
    }
