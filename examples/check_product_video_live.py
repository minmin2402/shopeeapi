"""
MinSign Native SDK v2.3.0 — Unified Product Video & Livestream Check Example
Checks in a single call whether a Shopee product has:
  1) Creator showcase videos ("Video từ Nhà Sáng Tạo" via affiliate.*/api/v3/gql)
  2) Intro product video (videoUrl from item detail)
  3) Shop ongoing livestream + whether itemId is pinned in the active live bag
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wrappers" / "python"))
from minsign_sdk import MinSignClient


def main() -> None:
    api_key = os.environ.get("MINSIGN_API_KEY", "YOUR_X_API_KEY")
    cookie = os.environ.get("SHOPEE_COOKIE", "")
    proxy = os.environ.get("SHOPEE_PROXY", "")

    sdk = MinSignClient(
        api_key=api_key,
        dll_path=str(Path(__file__).resolve().parents[1] / "bin" / "win-x64" / "minsign_sdk.dll"),
        default_country="VN",
    )

    res = sdk.check_product_video_live(
        product_url="https://shopee.vn/product/93822706/49956419421",
        country="VN",
        proxy=proxy,
        cookie=cookie,
    )
    print(json.dumps({
        "hasVideo": res.get("hasVideo"),
        "hasCreatorVideos": res.get("hasCreatorVideos"),
        "creatorVideoCount": res.get("creatorVideoCount"),
        "hasProductVideo": res.get("hasProductVideo"),
        "productVideoUrl": res.get("productVideoUrl"),
        "isLive": res.get("isLive"),
        "shopIsLive": res.get("shopIsLive"),
        "itemInLiveBag": res.get("itemInLiveBag"),
        "liveSessionId": res.get("liveSessionId"),
        "liveShareUrl": res.get("liveShareUrl"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
