"""Download the Springer Nature LaTeX template and keep the files the build needs.

Usage:
    python get_template.py [URL] [--style sn-apacite]

Saves sn-jnl.cls, the chosen .bst and the sample article (for reference)
into ../template/ next to this script, and writes the URL and date to
../template/SOURCE.txt. Run it again when Springer releases a new version.
"""
import datetime
import io
import pathlib
import sys
import zipfile

import requests

DEFAULT_URL = "https://cms-resources.apps.public.k8s.springernature.io/springer-cms/rest/v1/content/18782940/data/v12"
TEMPLATE_DIR = pathlib.Path(__file__).resolve().parent.parent / "template"


def main():
    args = sys.argv[1:]
    style = "sn-apacite"
    if "--style" in args:
        position = args.index("--style")
        style = args[position + 1]
        del args[position:position + 2]
    url = args[0] if args else DEFAULT_URL

    response = requests.get(url, timeout=120, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    archive = zipfile.ZipFile(io.BytesIO(response.content))
    wanted = {"sn-jnl.cls": "sn-jnl.cls", style + ".bst": style + ".bst", "sn-article.tex": "sn-article-sample.tex", "user-manual.pdf": "user-manual.pdf"}
    TEMPLATE_DIR.mkdir(exist_ok=True)
    found = []
    for name in archive.namelist():
        base = name.rsplit("/", 1)[-1]
        if base in wanted:
            (TEMPLATE_DIR / wanted[base]).write_bytes(archive.read(name))
            found.append(wanted[base])
    missing = sorted(set(wanted.values()) - set(found))
    (TEMPLATE_DIR / "SOURCE.txt").write_text(
        "Springer Nature LaTeX template\nURL: " + url + "\nDownloaded: " + datetime.date.today().isoformat() + "\nFiles: " + ", ".join(sorted(found)) + "\n",
        encoding="utf-8",
    )
    print("saved", ", ".join(sorted(found)), "to", TEMPLATE_DIR)
    if missing:
        print("MISSING in the archive:", ", ".join(missing))
        sys.exit(1)


if __name__ == "__main__":
    main()
