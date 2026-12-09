def validate_folder(folder):
    if not isinstance(folder, dict):
        return False

    return all(
        validate_document(doc)
        for doc in folder["documents"]
    ) and all(
        validate_folder(subfolder)
        for subfolder in folder["folders"]
    )


def validate_document(document):
    if not isinstance(document, dict):
        return False

    return (
        isinstance(document.get("title"), str)
        and isinstance(document.get("content"), str)
    )


data = {
    "documents": [{"title": "Report", "content": "Hello"}],
    "folders": [
        {
            "documents": [{"title": "Notes", "content": "Meeting"}],
            "folders": []
        }
    ]
}

print(validate_folder(data))  # True