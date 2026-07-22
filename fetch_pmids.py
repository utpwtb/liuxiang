"""
PubMed PMID 批量检索 + 摘要/DOI 下载 + 关键词筛选脚本

功能:
  1. 根据关键词搜索 PubMed
  2. 批量获取每篇论文的摘要和 DOI
  3. 筛选摘要中含 "Solitary Fibrous Tumor" 或 "Hemangiopericytoma" 的文章
  4. 输出三个文件:
     - pubmed_pmids_filtered.txt   (仅 PMID，一行一个)
     - pubmed_abstracts.tsv        (PMID + 摘要，TSV 格式)
     - pubmed_doi.txt              (仅 DOI，一行一个)

使用方法:
  python fetch_pmids.py
"""
import urllib.request
import urllib.parse
import time
import xml.etree.ElementTree as ET

# ============ 搜索关键词 ============
QUERY = (
    '("Solitary Fibrous Tumor" OR "Hemangiopericytoma") '
    'AND ("Skull Base" OR "Cranial Fossa" OR intracranial)'
)

# ============ 摘要筛选关键词 ============
FILTER_TERMS = ["Solitary Fibrous Tumor", "Hemangiopericytoma"]

# ============ 配置 ============
API_KEY = ""   # 可选: 填了提高速率限制到 10次/秒
EMAIL = ""     # NCBI 要求填邮箱
BATCH_SIZE = 200
DELAY = 0.1 if API_KEY else 0.34

# ============ 输出文件 ============
PMID_OUT = "pubmed_pmids_filtered.txt"
ABSTRACT_OUT = "pubmed_abstracts.tsv"
DOI_OUT = "pubmed_doi.txt"


def fetch_xml(url: str) -> ET.Element:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                return ET.parse(resp).getroot()
        except Exception as e:
            if attempt < 4:
                wait = (attempt + 1) * 2
                print(f"  请求失败 ({e})，{wait}秒后重试...")
                time.sleep(wait)
            else:
                raise


def search_pmids(query: str) -> list[str]:
    print(f"搜索: {query}")

    params = {
        "db": "pubmed", "term": query, "retmax": "1",
        "usehistory": "y", "tool": "fetch_pmids",
    }
    if API_KEY:
        params["api_key"] = API_KEY
    if EMAIL:
        params["email"] = EMAIL

    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(params)
    root = fetch_xml(url)
    count = int(root.findtext(".//Count", "0"))
    web_env = root.findtext(".//WebEnv")
    query_key = root.findtext(".//QueryKey")

    print(f"命中 {count} 篇")
    if count == 0:
        return []

    pmids = []
    for start in range(0, count, BATCH_SIZE):
        retmax = min(BATCH_SIZE, count - start)
        params2 = {
            "db": "pubmed", "query_key": query_key, "WebEnv": web_env,
            "retstart": str(start), "retmax": str(retmax),
            "retmode": "xml", "tool": "fetch_pmids",
        }
        if API_KEY:
            params2["api_key"] = API_KEY
        if EMAIL:
            params2["email"] = EMAIL

        url2 = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(params2)
        root2 = fetch_xml(url2)
        ids = [e.text for e in root2.findall(".//Id") if e.text]
        pmids.extend(ids)
        print(f"  获取 PMID: {start + 1}-{start + len(ids)} / {count}")
        if start + retmax < count:
            time.sleep(DELAY)

    return pmids


def fetch_details(pmids: list[str]) -> list[tuple[str, str, str]]:
    """批量获取摘要和 DOI，返回 [(pmid, abstract, doi), ...]"""
    results = []

    for i in range(0, len(pmids), BATCH_SIZE):
        batch = pmids[i:i + BATCH_SIZE]
        ids_str = ",".join(batch)
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?" + urllib.parse.urlencode({
            "db": "pubmed", "id": ids_str, "retmode": "xml", "rettype": "abstract",
            "tool": "fetch_pmids",
        })
        root = fetch_xml(url)

        for article in root.findall(".//PubmedArticle"):
            pmid = article.findtext(".//PMID", "")

            # 拼接摘要各段落
            abs_parts = []
            for abs_elem in article.findall(".//Abstract/AbstractText"):
                text = " ".join(abs_elem.itertext()).strip()
                if text:
                    abs_parts.append(text)
            abstract = " ".join(abs_parts)

            # 提取 DOI
            doi = ""
            for eid in article.findall(".//ELocationID"):
                if eid.get("EIdType") == "doi" and eid.text:
                    doi = eid.text
                    break

            results.append((pmid, abstract, doi))

        print(f"  获取详情: {i + 1}-{min(i + BATCH_SIZE, len(pmids))} / {len(pmids)}")
        if i + BATCH_SIZE < len(pmids):
            time.sleep(DELAY)

    return results


def filter_by_abstract(articles: list[tuple[str, str, str]]) -> list[tuple[str, str, str]]:
    """筛选摘要中含有关键词的文章 (case-insensitive)"""
    filtered = []
    for pmid, abstract, doi in articles:
        abstract_lower = abstract.lower()
        if any(term.lower() in abstract_lower for term in FILTER_TERMS):
            filtered.append((pmid, abstract, doi))
    return filtered


def save_results(filtered: list[tuple[str, str, str]]):
    # 1. 仅 PMID 的 txt
    with open(PMID_OUT, "w", encoding="utf-8") as f:
        for pmid, _, _ in filtered:
            f.write(pmid + "\n")

    # 2. PMID + 摘要的 TSV
    with open(ABSTRACT_OUT, "w", encoding="utf-8-sig") as f:
        f.write("PMID\tAbstract\n")
        for pmid, abstract, _ in filtered:
            clean_abstract = abstract.replace("\t", " ").replace("\n", " ").replace("\r", " ")
            f.write(f"{pmid}\t{clean_abstract}\n")

    # 3. 仅 DOI 的 txt
    doi_count = 0
    with open(DOI_OUT, "w", encoding="utf-8") as f:
        for _, _, doi in filtered:
            if doi:
                f.write(doi + "\n")
                doi_count += 1
            else:
                f.write("\n")

    print(f"\n仅 PMID: {PMID_OUT}")
    print(f"PMID + 摘要: {ABSTRACT_OUT}")
    print(f"仅 DOI ({doi_count}/{len(filtered)} 篇有 DOI): {DOI_OUT}")


def main():
    # 1. 搜索
    pmids = search_pmids(QUERY)
    if not pmids:
        print("无结果")
        return

    # 2. 批量获取详情
    print(f"\n开始获取 {len(pmids)} 篇论文的摘要和 DOI...")
    articles = fetch_details(pmids)

    print(f"获取成功: {len(articles)} 篇")

    # 3. 筛选
    filtered = filter_by_abstract(articles)
    print(f"筛选后（摘要含关键词）: {len(filtered)} 篇")
    print(f"排除: {len(articles) - len(filtered)} 篇（摘要中无 Solitary Fibrous Tumor 或 Hemangiopericytoma）")

    if not filtered:
        print("筛选后无结果")
        return

    # 4. 保存
    save_results(filtered)

    # 预览前 5 篇
    print(f"\n前 5 篇预览:")
    for pmid, abstract, doi in filtered[:5]:
        print(f"  [{pmid}] DOI:{doi or 'N/A'}  {abstract[:120]}...")


if __name__ == "__main__":
    main()
