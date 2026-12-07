def calculate_document_stats(file_path, text, pages):
    """
    Calculate document statistics.
    """

    file_size = file_path.stat().st_size / 1024

    word_count = len(text.split())

    character_count = len(text)

    reading_time = max(1, word_count // 200)

    return {
        "file_size": file_size,
        "pages": pages,
        "word_count": word_count,
        "character_count": character_count,
        "reading_time": reading_time,
    }