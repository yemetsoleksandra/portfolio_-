from pathlib import Path
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

# 1. Основні шляхи

base = Path(__file__).resolve().parent

source = base / "epub-fixed"

output = (
    base / "publications"
    / "oleksandra-yemets-portfolio-fixed.epub"
)

# 2. Перевірка необхідних файлів

required = [
    "mimetype",
    "META-INF/container.xml",
    "OEBPS/package.opf",
    "OEBPS/nav.xhtml",
    "OEBPS/styles/book.css",
    "OEBPS/text/cover.xhtml",
    "OEBPS/text/about.xhtml",
    "OEBPS/text/works.xhtml",
    "OEBPS/text/packaging.xhtml",
    "OEBPS/text/webdesign.xhtml",
    "OEBPS/images/cover.jpg",
    "OEBPS/images/portrait.jpg",
    "OEBPS/images/poster.png",
    "OEBPS/images/packaging.jpg",
    "OEBPS/images/webdesign.jpg"
]

for name in required:
    if not (source / name).is_file():
        raise FileNotFoundError(name)

# 3. Створення папки публікацій

output.parent.mkdir(
    parents=True,
    exist_ok=True
)

# 4. Пакування електронного видання

with ZipFile(output, "w") as epub:

    epub.writestr(
        "mimetype",
        "application/epub+zip",
        compress_type=ZIP_STORED
    )

    for file in sorted(source.rglob("*")):

        if file.is_file() and file != source / "mimetype":

            epub.write(
                file,
                file.relative_to(source).as_posix(),
                compress_type=ZIP_DEFLATED
            )

# 5. Перевірка структури архіву

with ZipFile(output, "r") as epub:

    first = epub.infolist()[0]

    assert first.filename == "mimetype"

    assert first.compress_type == ZIP_STORED

    assert first.extra == b""

    assert epub.read("mimetype") == b"application/epub+zip"

    assert epub.testzip() is None

# 6. Повідомлення про результат

print("Fixed Layout EPUB successfully created!")

print("Archive verification passed!")

print(output)
