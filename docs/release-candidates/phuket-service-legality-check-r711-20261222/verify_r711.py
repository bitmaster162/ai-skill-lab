#!/usr/bin/env python3
"""Offline QA verifier for the R711 (/phuket-service-legality-check) candidate bundle."""
from __future__ import annotations

import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

CANDIDATE_DIR = Path(__file__).resolve().parent
HTML_PATH = CANDIDATE_DIR / "phuket-service-legality-check.html"
TSX_PATH = CANDIDATE_DIR / "page.tsx"
MANIFEST_PATH = CANDIDATE_DIR / "R711_RELEASE_MANIFEST.json"

EXPECTED_TITLE = "Как проверить легальность сервиса на Пхукете | AI Skill Lab"
EXPECTED_DESC = "Как проверить юрлицо, лицензию и получателя оплаты на Пхукете до депозита: официальные реестры Таиланда (DBD, DOT, MOPH) и шаблон сверки с ИИ."
EXPECTED_H1 = "Как проверить легальность сервиса на Пхукете"
EXPECTED_TAGS = ["Пхукет", "Проверка контрагентов", "Реестры Таиланда", "Практический ИИ", "AI Skill Lab"]
REQUIRED_URLS = [
    "https://www.dot.go.th",
    "https://esvcs.dot.go.th/e-service/LicenseInformationPage",
    "https://spa-services.hss.moph.go.th/permit/spa/establishment",
    "https://spa-services.hss.moph.go.th",
    "https://www.dbd.go.th/",
    "https://datawarehouse.dbd.go.th/",
    "https://region2.prd.go.th/th/content/category/detail/id/9/iid/171354",
    "https://hss.moph.go.th/spa-service/",
    "https://aiskillab.work/phuket",
    "https://bitevo.work/phuket-ai-workflow",
]
EXPECTED_ORG_SAMEAS = [
    "https://t.me/BiTFormer",
    "https://wa.me/66649701204",
    "https://line.me/ti/p/~iwf555",
]


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.h1_count = 0
        self.h2_ids: list[str] = []
        self.links: list[dict[str, str]] = []
        self.metas: list[dict[str, str]] = []
        self.canonical: list[str] = []
        self.in_title = False
        self.title = ""
        self.in_jsonld = False
        self.jsonld_buf: list[str] = []
        self.jsonld_blocks: list[dict] = []
        self.inline_non_jsonld_scripts = 0
        self.style_attrs = 0
        self.tables = 0
        self.pre_blocks = 0
        self.html_lang = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k.lower(): (v or "") for k, v in attrs}
        if "style" in d:
            self.style_attrs += 1
        if tag == "html":
            self.html_lang = d.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "h2" and d.get("id"):
            self.h2_ids.append(d["id"])
        elif tag == "a":
            self.links.append(d)
        elif tag == "meta":
            self.metas.append(d)
        elif tag == "link" and d.get("rel") == "canonical":
            self.canonical.append(d.get("href", ""))
        elif tag == "table":
            self.tables += 1
        elif tag == "pre":
            self.pre_blocks += 1
        elif tag == "script":
            if d.get("type", "").lower() == "application/ld+json":
                self.in_jsonld = True
                self.jsonld_buf = []
            elif not d.get("src"):
                self.inline_non_jsonld_scripts += 1

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data
        if self.in_jsonld:
            self.jsonld_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_jsonld:
            self.jsonld_blocks.append(json.loads("".join(self.jsonld_buf)))
            self.in_jsonld = False
            self.jsonld_buf = []


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    html_text = HTML_PATH.read_text(encoding="utf-8")
    tsx_text = TSX_PATH.read_text(encoding="utf-8")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    # Verify manifest SHA-256 parity
    for fname, meta in manifest["files"].items():
        fp = CANDIDATE_DIR / fname
        assert fp.is_file(), f"Missing file: {fname}"
        assert fp.stat().st_size == meta["bytes"], f"Byte mismatch: {fname}"
        assert sha256_file(fp) == meta["sha256"], f"SHA mismatch: {fname}"

    p = PageInspector()
    p.feed(html_text)

    assert p.html_lang == "ru"
    assert p.title == EXPECTED_TITLE
    assert len(p.title) == 59
    assert p.canonical == ["https://aiskillab.work/phuket-service-legality-check"]
    assert p.h1_count == 1
    assert f"<h1>{EXPECTED_H1}</h1>" in html_text
    assert len(p.h2_ids) >= 5
    assert p.style_attrs == 0
    assert p.inline_non_jsonld_scripts == 0
    assert p.tables == 1
    assert p.pre_blocks == 1

    meta_by_name = {m["name"]: m.get("content", "") for m in p.metas if m.get("name")}
    meta_by_prop = {m["property"]: m.get("content", "") for m in p.metas if m.get("property")}
    assert meta_by_name["description"] == EXPECTED_DESC
    assert len(meta_by_name["description"]) == 142
    assert meta_by_prop["og:title"] == EXPECTED_TITLE
    assert meta_by_name["twitter:title"] == EXPECTED_TITLE
    assert meta_by_prop["og:description"] == EXPECTED_DESC
    assert meta_by_name["twitter:description"] == EXPECTED_DESC

    # Tags, clean draft markers, and forbidden strings
    for tag in EXPECTED_TAGS:
        assert tag in html_text, f"Missing tag: {tag}"
    for bad in ["Редакционный черновик R711", "_____", "TODO", "TBD", "/diagnostic", "$290", "$890", "$390"]:
        assert bad not in html_text, f"Forbidden draft/stale token in HTML: {bad}"
    assert "ปกติ" in html_text
    assert "Could you send me the operator’s registered Thai name" in html_text

    # Links and rel=noopener for external target=_blank
    hrefs = {a.get("href", "") for a in p.links}
    for url in REQUIRED_URLS:
        assert url in hrefs, f"Missing required URL in HTML: {url}"
        assert url in tsx_text, f"Missing required URL in TSX: {url}"
    for a in p.links:
        if a.get("target") == "_blank":
            assert "noopener" in a.get("rel", ""), f"External link missing noopener: {a}"

    # JSON-LD contract checks
    types = {obj.get("@type") for obj in p.jsonld_blocks}
    assert types == {"EducationalOrganization", "Article", "BreadcrumbList"}, f"Unexpected JSON-LD types: {types}"
    org = next(obj for obj in p.jsonld_blocks if obj.get("@type") == "EducationalOrganization")
    assert org["sameAs"] == EXPECTED_ORG_SAMEAS

    # Workshop shell markers
    for marker in ['class="workshopHeader"', 'class="reachBlock"', 'class="workshopFooter"', 'href="/phuket-universe"']:
        assert marker in html_text, f"Missing Workshop shell marker: {marker}"

    # Zero Python bytecode artifacts in candidate directory
    pyc = list(CANDIDATE_DIR.rglob("*.pyc")) + list(CANDIDATE_DIR.rglob("__pycache__"))
    assert not pyc, f"Forbidden Python artifacts: {pyc}"

    print(
        f"R711_CANDIDATE_VERIFY=PASS files={len(manifest['files'])} "
        f"title_len={len(p.title)} desc_len={len(p.description if hasattr(p, 'description') else meta_by_name['description'])} "
        f"h1={p.h1_count} h2={len(p.h2_ids)} required_urls={len(REQUIRED_URLS)} jsonld={len(p.jsonld_blocks)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
