"""TikTok scraper in Python: search videos by keyword, then pull the comments of a video.

  python main.py search "python tutorial" --out videos.csv
  python main.py comments https://www.tiktok.com/@user/video/<id> --out comments.csv
"""
import argparse

from everyinfra import call, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="videos for a keyword")
    s.add_argument("keyword")
    c = sub.add_parser("comments", help="comments of one video")
    c.add_argument("url", help="video URL")
    for x in (s, c):
        x.add_argument("--out", help="write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        data = call("tiktok", "search", {"keyword": a.keyword})
    else:
        data = call("tiktok", "comments", {"url": a.url})
    report(data, a.out)


if __name__ == "__main__":
    main()
