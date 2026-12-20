"""Link a midterm's cell to what it covers; other items are left as they are."""

def link_exam(item, exam_of):
    """Link a midterm's cell to what it covers; other items are left as they are."""
    exam = exam_of.get(item.get("key"))
    if exam is None:
        return item["text"]
    return f"[{item['text']}][{exam}]"
