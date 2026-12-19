
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

base = Path.cwd()
source = base / "epub-portfolio"

output = (
    base / "publications"
    / "oleksandra-yemets-portfolio-reflowable.epub"
)

if not (source / "OEBPS" / "package.opf").is_file():
    raise FileNotFoundError("EPUB source not found")

output.parent.mkdir(parents=True, exist_ok=True)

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

with ZipFile(output, "r") as epub:

    first = epub.infolist()[0]

    assert first.filename == "mimetype"
    assert first.compress_type == ZIP_STORED
    assert first.extra == b""
    assert epub.read("mimetype") == b"application/epub+zip"
    assert epub.testzip() is None

print("Reflowable EPUB successfully created!")
print("Archive verification passed!")
print(output)
