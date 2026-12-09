#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 MinSign Native Universal SDK (minsign_sdk.dll v2.4.0)
 Ví Dụ Thực Tế: Đẩy & Giữ Mắt Shopee Live Bằng "API Tiết Kiệm" (7 Lượt/Mắt/Giờ)
 Web Docs: https://vip-sign.minmintool.site/docs/minsign-native-sdk
 GitHub:   https://github.com/minmin2402/shopeeapi
================================================================================
 Chạy ngay (không cần pip install bất kỳ thư viện ngoài nào):
   python examples/buff_view_shopee_live.py
"""
import os
import sys
import time
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from wrappers.python.minsign_sdk import MinSignClient


API_KEY = os.environ.get("MINSIGN_API_KEY", "YOUR_X_API_KEY_HERE")
LIVE_URL = "https://live.shopee.vn/share?from=live&session=12345678"

PROXY_LIST = [
    # "103.145.22.11:8080:user1:pass1",
    # "http://user:pass_session-{session}@gw.dataimpulse.com:823",
]

COOKIE_LIST = [
    # Khuyên dùng Cookie trích từ App Mobile (có đủ SPC_ST, SPC_F, SPC_U/userid) để giữ UID thật
]


def main() -> None:
    if API_KEY == "YOUR_X_API_KEY_HERE":
        print("[!] Vui lòng thay YOUR_X_API_KEY_HERE bằng X-API-Key tại https://vip-sign.minmintool.site/dashboard")
        return

    sdk = MinSignClient(
        api_key=API_KEY,
        signer_url="https://vip-sign.minmintool.site",
        vault_file_path="./minsign_data/devices_vault.json",
        default_country="VN",
    )

    if COOKIE_LIST:
        print("[*] Bước 1: Chấm điểm trường Cookie miễn phí (0 lượt ký)...")
        scored = sdk.score_live_cookies(
            cookies=COOKIE_LIST,
            proxies=PROXY_LIST,
            proxy_mode="group_n",
            accounts_per_proxy=3,
        )
        print(f"    -> Cookie đủ trường giữ UID thật: {scored.get('readyForLiveUidCount')}/{scored.get('totalCookies')}")

    print(f"\n[*] Bước 2 (KHUYÊN DÙNG): Khởi chạy 'API Tiết Kiệm' giữ mắt liên tục 60 phút (7 lượt ký / 1 mắt / 1 giờ)...")
    eco = sdk.start_eco_live_buff(
        live_url=LIVE_URL,
        country="VN",
        viewer_count=25,
        duration_minutes=60,
        cookies=COOKIE_LIST,
        proxies=PROXY_LIST,
        proxy_mode="group_n",
        accounts_per_proxy=3,
        allow_guest_fill=True,
    )
    job = eco.get("job") or {}
    job_id = job.get("jobId")
    print(f"    -> Đã chạy Eco Job {job_id} | Tổng lượt ký: {job.get('totalSignsCharged')} lượt")

    if job_id:
        time.sleep(3)
        st = sdk.get_eco_live_buff_status(job_id=job_id)
        print(
            f"    -> Trạng thái Cloud: {st.get('status')} | Active WS: {st.get('activeWs')}/{st.get('targetEyes')} | "
            f"Real UID: {st.get('realUidWs')} | Room Viewers: {st.get('viewerCount')}"
        )


if __name__ == "__main__":
    main()
