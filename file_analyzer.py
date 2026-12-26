import hashlib
from collections import defaultdict
from io import BytesIO

import pandas as pd
from PIL import Image, UnidentifiedImageError


def calculate_hash(file_bytes):
    """Return the SHA-256 hash of file contents."""
    return hashlib.sha256(file_bytes).hexdigest()


def get_file_category(filename):
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    categories = {
        "Images": {"jpg", "jpeg", "png", "gif", "bmp", "webp", "tiff"},
        "Documents": {"pdf", "doc", "docx", "txt", "csv", "xlsx", "pptx"},
        "Videos": {"mp4", "mkv", "mov", "avi", "webm"},
        "Audio": {"mp3", "wav", "aac", "flac", "ogg"},
        "Archives": {"zip", "rar", "7z", "tar", "gz"},
        "Code": {"py", "js", "html", "css", "java", "cpp", "json"}
    }

    for category, extensions in categories.items():
        if extension in extensions:
            return category

    return "Other"


def get_image_metadata(file_bytes):
    """Extract image dimensions when the file is a valid image."""
    try:
        with Image.open(BytesIO(file_bytes)) as image:
            return {
                "Image Width": image.width,
                "Image Height": image.height,
                "Image Format": image.format or "Unknown"
            }

    except (UnidentifiedImageError, OSError, ValueError):
        return {
            "Image Width": None,
            "Image Height": None,
            "Image Format": None
        }


def analyze_files(uploaded_files):
    """Analyze uploaded files and identify exact duplicates."""

    records = []
    hash_groups = defaultdict(list)

    for index, uploaded_file in enumerate(uploaded_files):

        file_bytes = uploaded_file.getvalue()

        if not file_bytes:
            continue

        file_hash = calculate_hash(file_bytes)
        file_size = len(file_bytes)
        filename = uploaded_file.name

        image_data = get_image_metadata(file_bytes)

        record = {
            "File ID": index + 1,
            "File Name": filename,
            "File Type": get_file_category(filename),
            "Extension": (
                filename.rsplit(".", 1)[-1].lower()
                if "." in filename else "No extension"
            ),
            "Size (Bytes)": file_size,
            "Size (KB)": round(file_size / 1024, 2),
            "SHA-256": file_hash,
            "Duplicate": False,
            **image_data
        }

        records.append(record)
        hash_groups[file_hash].append(len(records) - 1)

    for indices in hash_groups.values():
        if len(indices) > 1:
            for index in indices:
                records[index]["Duplicate"] = True

    df = pd.DataFrame(records)

    if df.empty:
        return df, 0, 0

    # Keep one copy of each unique file.
    storage_savings = 0

    for indices in hash_groups.values():
        if len(indices) > 1:
            duplicate_indices = indices[1:]

            storage_savings += sum(
                records[index]["Size (Bytes)"]
                for index in duplicate_indices
            )

    duplicate_groups = sum(
        1 for indices in hash_groups.values()
        if len(indices) > 1
    )

    return df, storage_savings, duplicate_groups    