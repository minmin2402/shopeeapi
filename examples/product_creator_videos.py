"""
MinSign Native SDK v2.2.0 — Product Creator Videos ("Video từ Nhà Sáng Tạo") Example
Resolves s.shopee.* shortlinks or canonical product URLs, extracts top creator videos,
enriches @creator usernames from sv.shopee.*/share-video, and prints views/likes/MP4 URLs.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wrappers" / "python"))
from minsign_sdk import MinSignClient


def main() -> None:
    api_key = os.environ.get("MINSIGN_API_KEY", "YOUR_X_API_KEY")
    cookie = os.environ.get("SHOPEE_COOKIE", "SPC_U=...; SPC_ST=...; csrftoken=...;")

    sdk = MinSignClient(
        api_key=api_key,
        dll_path=str(Path(__file__).resolve().parents[1] / "bin" / "win-x64" / "minsign_sdk.dll"),
        default_country="VN",
    )

    product_links = [
        "https://s.shopee.vn/2VtbCEdPqj",
        "https://s.shopee.vn/8fUEXbAnjk",
        "https://s.shopee.vn/1qduP3rwPs",
    ]

    for url in product_links:
        res = sdk.get_product_creator_videos(
            cookie=cookie,
            product_url=url,
            enrich_creators=True,
            country="VN",
        )
        print(f"\n=== {url} -> shopId={res.get('shopId')} itemId={res.get('itemId')} (count={res.get('count')}, hasSeeMore={res.get('hasSeeMore')}) ===")
        for v in res.get("videos", []):
            creator = v.get("creator") or {}
            print(
                f"  - @{creator.get('name') or 'unknown'} | views={v.get('viewCount')} | "
                f"likes={v.get('likeCount')} | comments={v.get('commentCount')} | "
                f"share={v.get('shareUrl')} | mp4={v.get('mp4Url')}"
            )


if __name__ == "__main__":
    main()
