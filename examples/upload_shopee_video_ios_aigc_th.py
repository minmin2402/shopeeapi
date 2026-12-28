"""
Shopee Video Upload (TH) — iOS Signing + AI-Generated Label (is_creator_claim_aigc) + Affiliate Cart
Requires: MinSign Native SDK v2.7.1+ (bin/minsign_sdk.dll)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "wrappers", "python"))
from minsign_sdk import MinSignSDK

# Leave SHOPEE_COOKIE empty here and inject your own Shopee TH cookie at runtime (cookie stays 100% local)
MINSIGN_API_KEY = os.environ.get("MINSIGN_API_KEY", "YOUR_MINSIGN_API_KEY")
SIGNER_URL = os.environ.get("MINSIGN_URL", "https://vip-sign.minmintool.site")
SHOPEE_COOKIE = ""  # <-- Paste your Shopee TH cookie here (SPC_ST=...; SPC_U=...; ...)
TH_PROXY = ""       # <-- Recommended: Thailand residential/4G proxy, e.g. "http://user:pass@ip:port"
ACCOUNT_ID = "th_acc_01"
DEVICE_ID = "th_ios_01"


def main():
    if not SHOPEE_COOKIE.strip():
        raise ValueError("Please set SHOPEE_COOKIE before running.")

    dll_path = os.path.join(os.path.dirname(__file__), "..", "bin", "minsign_sdk.dll")
    sdk = MinSignSDK(
        dll_path=dll_path,
        api_key=MINSIGN_API_KEY,
        signer_url=SIGNER_URL,
        default_country="TH",
    )

    # 1) Bind persistent device fingerprint once per account (stored locally in devices_vault.json)
    bind_res = sdk.bind_account_device(
        cookie=SHOPEE_COOKIE,
        account_id=ACCOUNT_ID,
        device_id=DEVICE_ID,
        country="TH",
        platform="ios",
    )
    print("Bound device:", bind_res.get("device", {}).get("deviceId"))

    # 2) Upload Shopee Video with AI label + Affiliate products using iOS signing (2 signs: precheck + create)
    res = sdk.upload_shopee_video(
        video_path="./demo_ai_video.mp4",
        cookie=SHOPEE_COOKIE,
        caption="รีวิวสินค้า AI #รีวิวช้อปปี้",
        hashtags=["รีวิวช้อปปี้"],
        products=[
            {
                "itemId": 24567890123,
                "shopId": 123456789,
                "customName": "Product Name",
            }
        ],
        country="TH",
        proxy=TH_PROXY,
        account_id=ACCOUNT_ID,
        device_id=DEVICE_ID,
        mutate_mp4=True,
        is_creator_claim_aigc=True,
        platform="ios",
    )
    print("Upload result:", res)


if __name__ == "__main__":
    main()
