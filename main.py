"""Naver API 示例（Naver API in Python）。

  python main.py search "서울 맛집" --out posts.csv       # 搜文章 / search posts
  python main.py post "<文章链接>" --out post.json        # 文章正文 / post
  python main.py comments "<文章链接>" --out comments.csv # 文章评论 / comments
"""
import argparse

from everyinfra import fetch, report

CONTENT_TYPES = ["blog_only", "both_blog_cafe", "cafe_only"]
SORTS = ["newest", "relevance"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜文章 / search posts")
    s.add_argument("keyword")
    s.add_argument("--content-type", choices=CONTENT_TYPES, help="blog_only / cafe_only / both_blog_cafe")
    s.add_argument("--sort", choices=SORTS, help="relevance / newest")
    po = sub.add_parser("post", help="文章正文 / one post")
    po.add_argument("url")
    c = sub.add_parser("comments", help="文章评论 / comments on a post")
    c.add_argument("url")
    for x in (s, po, c):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"content_type": a.content_type} if a.content_type else {}), **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "post":
        rows, charged = fetch("post", {"url": a.url})
    else:
        rows, charged = fetch("comments", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
