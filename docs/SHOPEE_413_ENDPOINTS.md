# Shopee Full 413-API Catalog & 8-Country Domain Matrix (`v2.7.0`)

All **413 Shopee endpoints** across **18 categories** can be invoked directly via:
- **REST Signing:** `POST /api/v1/sign` (Android `3.87.12`), `POST /api/v1/sign-ios` (iOS Mach-O `3.86.40`), `POST /api/v1/sign-web` (Chrome 131)
- **Native DLL (`minsign_sdk.dll` v2.7.0):** `MinSign_CallShopeeAPI({"slug": "...", "country": "VN", "platform": "ios", ...})` or `MinSign_Invoke(slug, reqJson)`

## Supported 8 Shopee Regions

| Country | `mall` Domain | `live` Domain | `sv` (Video) Domain | `affiliate` Domain |
| :--- | :--- | :--- | :--- | :--- |
| **VN** | `mall.shopee.vn` | `live.shopee.vn` | `sv.shopee.vn` | `affiliate.shopee.vn` |
| **ID** | `mall.shopee.co.id` | `live.shopee.co.id` | `sv.shopee.co.id` | `affiliate.shopee.co.id` |
| **TH** | `mall.shopee.co.th` | `live.shopee.co.th` | `sv.shopee.co.th` | `affiliate.shopee.co.th` |
| **MY** | `mall.shopee.com.my` | `live.shopee.com.my` | `sv.shopee.com.my` | `affiliate.shopee.com.my` |
| **PH** | `mall.shopee.ph` | `live.shopee.ph` | `sv.shopee.ph` | `affiliate.shopee.ph` |
| **SG** | `mall.shopee.sg` | `live.shopee.sg` | `sv.shopee.sg` | `affiliate.shopee.sg` |
| **TW** | `mall.shopee.tw` | `live.shopee.tw` | `sv.shopee.tw` | `affiliate.shopee.tw` |
| **BR** | `mall.shopee.com.br` | `live.shopee.com.br` | `sv.shopee.com.br` | `affiliate.shopee.com.br` |

## Ký & Bảo mật

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `sign_request` | `POST` | `mall.* /api/v4/sign_request` | Shopee API - Ký yêu cầu Shopee toàn diện (x-sap-sec, x-sap-ri, x-sap-awesome, Aegis Live Auth, ...) |
## Cookie & Phiên cá nhân

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 2 | `add_cookie` | `POST` | `mall.* /api/v4/add_cookie` | Shopee API - Thêm 1 hoặc nhiều Cookie Shopee vào Pool của API Key |
| 3 | `get_cookie_guide` | `GET` | `mall.* /api/v4/get_cookie_guide` | Shopee API - Hướng dẫn lấy & cấu hình Pool nhiều Cookie Shopee theo API Key |
| 4 | `get_cookie_status` | `GET` | `mall.* /api/v4/get_cookie_status` | Shopee API - Trạng thái Pool Cookie & Phiên Shopee đang sử dụng |
| 5 | `verify_cookie` | `GET` | `mall.* /api/v4/verify_cookie` | Shopee API - Kiểm tra Cookie hoặc toàn bộ Pool Cookie còn sống (LIVE) hay hết hạn |
| 6 | `parse_cookie` | `POST` | `mall.* /api/v4/parse_cookie` | Shopee API - Bóc tách & chuẩn hóa Cookie (Netscape / Header / JSON / cURL) |
| 7 | `update_cookie_items` | `POST` | `mall.* /api/v4/update_cookie_items` | Shopee API - Cập nhật trường Cookie, Proxy hoặc bật/tắt 1 slot trong Pool |
| 8 | `delete_cookie` | `POST` | `mall.* /api/v4/delete_cookie` | Shopee API - Xóa 1 Cookie theo cookie_id hoặc xóa toàn bộ Pool Cookie |
| 9 | `list_cookies` | `GET` | `mall.* /api/v4/list_cookies` | Shopee API - Danh sách toàn bộ Cookie Shopee trong Pool của API Key |
## Affiliate & Rút gọn Link

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 10 | `batch_create_affiliate_links` | `POST` | `affiliate.* /api/v3/batch_create_affiliate_links` | Shopee API - Tạo hàng loạt link Affiliate từ danh sách URL |
| 11 | `batch_create_product_affiliate_links` | `POST` | `affiliate.* /api/v3/batch_create_product_affiliate_links` | Shopee API - Tạo hàng loạt link Affiliate theo danh sách Sản phẩm |
| 12 | `check_affiliate_ams_whitelist` | `GET` | `affiliate.* /api/v3/check_affiliate_ams_whitelist` | Shopee API - Kiểm tra trạng thái Whitelist AMS (Affiliate Marketing Solutions) |
| 13 | `check_affiliate_program_permission` | `GET` | `affiliate.* /api/v3/check_affiliate_program_permission` | Shopee API - Kiểm tra quyền tham gia chương trình Shopee Affiliate |
| 14 | `create_affiliate_link` | `POST` | `affiliate.* /api/v3/create_affiliate_link` | Shopee API - Tạo link tiếp thị liên kết Shopee Affiliate (Custom Link) |
| 15 | `create_campaign_affiliate_link` | `POST` | `affiliate.* /api/v3/create_campaign_affiliate_link` | Shopee API - Tạo link Affiliate cho Chiến dịch khuyến mãi (Campaign Link) |
| 16 | `create_product_affiliate_link` | `POST` | `affiliate.* /api/v3/create_product_affiliate_link` | Shopee API - Tạo link Affiliate cho sản phẩm theo Shop ID & Item ID |
| 17 | `create_shop_affiliate_link` | `POST` | `affiliate.* /api/v3/create_shop_affiliate_link` | Shopee API - Tạo link Affiliate tiếp thị cho Cửa hàng (Shop Offer Link) |
| 18 | `generate_universal_deeplink` | `POST` | `affiliate.* /api/v3/generate_universal_deeplink` | Shopee API - Tạo Universal Link & App Deeplink mở ứng dụng Shopee |
| 19 | `query_affiliate_campaign_offers` | `GET` | `affiliate.* /api/v3/query_affiliate_campaign_offers` | Shopee API - Danh sách chiến dịch tiếp thị Shopee Affiliate (Campaign Offers) |
| 20 | `query_affiliate_checkout_cap` | `GET` | `affiliate.* /api/v3/query_affiliate_checkout_cap` | Shopee API - Kiểm tra hạn mức đơn hàng nhận hoa hồng Affiliate |
| 21 | `query_affiliate_conversion_report` | `GET` | `affiliate.* /api/v3/query_affiliate_conversion_report` | Shopee API - Báo cáo chuyển đổi & Đơn hàng Shopee Affiliate |
| 22 | `query_affiliate_leaderboard_update_time` | `GET` | `affiliate.* /api/v3/query_affiliate_leaderboard_update_time` | Shopee API - Thời gian cập nhật bảng xếp hạng doanh thu Affiliate |
| 23 | `query_affiliate_mcn_partnership` | `GET` | `affiliate.* /api/v3/query_affiliate_mcn_partnership` | Shopee API - Chi tiết Hợp đồng Đối tác MCN & Yêu cầu Chờ duyệt (mcnOngoingPartnershipDetailAndPendingRequest) |
| 24 | `query_affiliate_product_offer_detail` | `GET` | `affiliate.* /api/v3/query_affiliate_product_offer_detail` | Shopee API - Chi tiết ưu đãi Affiliate của Sản phẩm (Product Offer Detail) |
| 25 | `query_affiliate_product_offers` | `GET` | `affiliate.* /api/v3/query_affiliate_product_offers` | Shopee API - Danh sách sản phẩm hoa hồng Shopee Affiliate (Product Offers) |
| 26 | `query_affiliate_program_config` | `GET` | `affiliate.* /api/v3/query_affiliate_program_config` | Shopee API - Cấu hình hệ thống & Mức hoa hồng Shopee Affiliate |
| 27 | `query_affiliate_shop_offer_detail` | `GET` | `affiliate.* /api/v3/query_affiliate_shop_offer_detail` | Shopee API - Chi tiết chương trình Affiliate của Cửa hàng (Shop Offer Detail) |
| 28 | `query_affiliate_shop_offers` | `GET` | `affiliate.* /api/v3/query_affiliate_shop_offers` | Shopee API - Danh sách cửa hàng hoa hồng Shopee Affiliate (Shop/Brand Offers) |
| 29 | `get_mcn_partnership` | `GET` | `affiliate.* /api/v3/get_mcn_partnership` | Shopee API - Chi tiết Hợp đồng Đối tác MCN & Yêu cầu Chờ duyệt trên Shopee App (mcnOngoingPartnershipDetailAndPendingRequest) |
| 30 | `parse_shopee_product_url` | `GET` | `affiliate.* /api/v3/parse_shopee_product_url` | Shopee API - Bóc tách Shop ID & Item ID từ mọi định dạng URL Shopee |
| 31 | `resolve_affiliate_link` | `GET` | `affiliate.* /api/v3/resolve_affiliate_link` | Shopee API - Giải mã link rút gọn Shopee & Phân tích tham số Affiliate |
## Sản phẩm (Product)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 32 | `check_video_downloadable` | `GET` | `sv.* /api/v2/video/check_video_downloadable` | Shopee API - Kiểm tra quyền tải xuống Video sản phẩm |
| 33 | `query_affiliate_items` | `POST` | `affiliate.* /api/v3/query_affiliate_items` | Shopee API - Danh sách sản phẩm Affiliate |
| 34 | `get_cart_panel` | `GET` | `mall.* /api/v4/cart/get_cart_panel` | Shopee API - Bảng phân loại & tồn kho giỏ hàng |
| 35 | `get_item_batch` | `POST` | `mall.* /api/v4/chat/get_item_batch` | Shopee API - Truy vấn hàng loạt sản phẩm qua cổng Chat Ngay (/api/v4/chat/get_item_batch) |
| 36 | `get_item_category` | `GET` | `mall.* /api/v4/get_item_category` | Shopee API - Danh mục ngành hàng của sản phẩm |
| 37 | `get_item_detail` | `GET` | `mall.* /api/v4/item/get` | Shopee API - Thông tin chi tiết sản phẩm (/api/v4/item/get) |
| 38 | `get_item_detail_chat` | `POST` | `mall.* /api/v4/chat/get_item_detail` | Shopee API - Chi tiết sản phẩm qua cổng Chat Ngay (/api/v4/chat/get_item_detail) |
| 39 | `get_item_detail_for_insertion` | `GET` | `mall.* /api/v4/get_item_detail_for_insertion` | Shopee API - Chi tiết sản phẩm để gắn thẻ Video/Live |
| 40 | `get_item_list` | `POST` | `mall.* /api/v4/item/get_list` | Shopee API - Danh sách thẻ sản phẩm hàng loạt (Item Cards V4 - /api/v4/item/get_list) |
| 41 | `get_item_model_list` | `GET` | `mall.* /api/v4/get_item_model_list` | Shopee API - Danh sách phân loại sản phẩm (Size/Màu/Tồn kho) |
| 42 | `get_item_ratings` | `GET` | `mall.* /api/v4/get_item_ratings` | Shopee API - Danh sách đánh giá & bình luận sản phẩm |
| 43 | `get_item_snapshot` | `POST` | `mall.* /api/v4/get_item_snapshot` | Shopee API - Ảnh chụp lịch sử sản phẩm (Snapshot) |
| 44 | `get_item_sold_out_models` | `GET` | `mall.* /api/v4/get_item_sold_out_models` | Shopee API - Phân loại hàng đã bán hết của sản phẩm |
| 45 | `get_lptab_item` | `POST` | `mall.* /api/v4/get_lptab_item` | Shopee API - Sản phẩm trên tab Shopee Live |
| 46 | `get_opaanlp_item_category` | `GET` | `mall.* /api/v4/get_opaanlp_item_category` | Shopee API - Danh mục sản phẩm qua cổng OPAANLP Affiliate |
| 47 | `get_opaanlp_item_info` | `GET` | `mall.* /api/v4/get_opaanlp_item_info` | Shopee API - Thông tin sản phẩm qua cổng OPAANLP Affiliate |
| 48 | `get_opalp_item_info` | `GET` | `mall.* /api/v4/get_opalp_item_info` | Shopee API - Thông tin sản phẩm qua cổng OPA Prefetch |
| 49 | `get_opalp_pf_image` | `GET` | `mall.* /api/v4/get_opalp_pf_image` | Shopee API - Ảnh bìa quảng cáo Prefetch sản phẩm (OPA) |
| 50 | `get_pdp` | `GET` | `mall.* /api/v4/pdp/get` | Shopee API - Chi tiết sản phẩm (PDP - /api/v4/pdp/get) |
| 51 | `get_product_info` | `GET` | `mall.* /api/v1/affiliate/item/list` | Shopee API - Thông tin sản phẩm (/seller_app/api/v1/affiliate/item/list) |
| 52 | `get_product_info_batch` | `POST` | `mall.* /api/v1/affiliate/item/list` | Shopee API - Thông tin hàng loạt sản phẩm (/seller_app/api/v1/affiliate/item/list) |
| 53 | `get_product_quick_view` | `GET` | `mall.* /api/v4/get_product_quick_view` | Shopee API - Xem nhanh thông tin sản phẩm (QuickView) |
## Tìm kiếm & Xu hướng

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 54 | `add_item_blacklist` | `POST` | `mall.* /api/v2/voucher_wallet/add_item_blacklist` | Shopee API - Ẩn sản phẩm khỏi gợi ý |
| 55 | `batch_get_item_trans_data` | `POST` | `mall.* /api/v2/voucher_wallet/batch_get_item_trans_data` | Shopee API - Dịch tự động tiêu đề sản phẩm hàng loạt |
| 56 | `check_live_stream_ads_status` | `POST` | `live.* /api/v1/check_live_stream_ads_status` | Shopee API - Kiểm tra trạng thái quảng cáo Livestream trang chủ |
| 57 | `delete_image_search_recently_viewed` | `POST` | `mall.* /api/v2/voucher_wallet/delete_image_search_recently_viewed` | Shopee API - Xóa lịch sử đã xem trong Tìm kiếm bằng hình ảnh |
| 58 | `dismiss_page_reminder` | `POST` | `mall.* /api/v2/voucher_wallet/dismiss_page_reminder` | Shopee API - Đóng thông báo nhắc nhở trên trang chủ |
| 59 | `find_similar_products_by_image` | `POST` | `mall.* /api/v2/voucher_wallet/find_similar_products_by_image` | Shopee API - Tìm sản phẩm tương tự & lựa chọn giá rẻ hơn theo Sản phẩm hoặc Hình ảnh |
| 60 | `flash_sale_batch_get_items` | `POST` | `mall.* /api/v2/voucher_wallet/flash_sale_batch_get_items` | Shopee API - Chi tiết hàng loạt sản phẩm Flash Sale |
| 61 | `follow_shop` | `POST` | `mall.* /api/v2/voucher_wallet/follow_shop` | Shopee API - Theo dõi hoặc bỏ theo dõi Cửa hàng (Follow Shop) |
| 62 | `get_bottom_tab_bar` | `POST` | `mall.* /api/v2/voucher_wallet/get_bottom_tab_bar` | Shopee API - Cấu hình thanh điều hướng dưới cùng (Bottom Tab Bar) |
| 63 | `get_category_tree` | `GET` | `mall.* /api/v2/voucher_wallet/get_category_tree` | Shopee API - Cây danh mục ngành hàng toàn sàn Shopee |
| 64 | `get_fashion_image_search_discover` | `POST` | `mall.* /api/v2/voucher_wallet/get_fashion_image_search_discover` | Shopee API - Khám phá hình ảnh thời trang & sản phẩm xu hướng Tìm kiếm hình ảnh |
| 65 | `get_flash_sale_items` | `GET` | `mall.* /api/v2/voucher_wallet/get_flash_sale_items` | Shopee API - Danh sách sản phẩm trong khung giờ Flash Sale |
| 66 | `get_flash_sale_sessions` | `GET` | `mall.* /api/v2/voucher_wallet/get_flash_sale_sessions` | Shopee API - Danh sách các khung giờ Flash Sale trong ngày |
| 67 | `get_footer_layout` | `GET` | `mall.* /api/v2/voucher_wallet/get_footer_layout` | Shopee API - Cấu hình bố cục chân trang (Footer Layout) |
| 68 | `get_homepage_banners` | `GET` | `mall.* /api/v2/voucher_wallet/get_homepage_banners` | Shopee API - Danh sách Banner quảng cáo trên trang chủ |
| 69 | `get_homepage_campaign_modules` | `GET` | `mall.* /api/v2/voucher_wallet/get_homepage_campaign_modules` | Shopee API - Các module chiến dịch khuyến mãi trên trang chủ |
| 70 | `get_homepage_category_list` | `GET` | `mall.* /api/v2/voucher_wallet/get_homepage_category_list` | Shopee API - Danh sách danh mục nổi bật trên trang chủ |
| 71 | `get_homepage_recommend` | `GET` | `mall.* /api/v2/voucher_wallet/get_homepage_recommend` | Shopee API - Danh sách sản phẩm Gợi Ý Hôm Nay (Daily Discover) |
| 72 | `get_homepage_templates` | `GET` | `mall.* /api/v2/voucher_wallet/get_homepage_templates` | Shopee API - Cấu hình giao diện mẫu trang chủ |
| 73 | `get_hot_picks` | `POST` | `mall.* /api/v2/voucher_wallet/get_hot_picks` | Shopee API - Sản phẩm xu hướng (Hot Picks) |
| 74 | `get_image_bounding_box` | `POST` | `mall.* /api/v2/voucher_wallet/get_image_bounding_box` | Shopee API - Nhận diện vùng chứa sản phẩm (Bounding Box) trong Hình ảnh |
| 75 | `get_image_search_cheaper_options` | `POST` | `mall.* /api/v2/voucher_wallet/get_image_search_cheaper_options` | Shopee API - Tìm các lựa chọn giá rẻ hơn cùng mẫu ảnh (Image Search Cheaper Options) |
| 76 | `get_image_search_recently_viewed` | `GET` | `mall.* /api/v2/voucher_wallet/get_image_search_recently_viewed` | Shopee API - Lịch sử sản phẩm đã xem qua Tìm kiếm bằng hình ảnh |
| 77 | `get_image_search_recommend_items` | `POST` | `mall.* /api/v2/voucher_wallet/get_image_search_recommend_items` | Shopee API - Danh sách sản phẩm đề xuất mở rộng từ Tìm kiếm bằng hình ảnh |
| 78 | `get_native_homepage` | `POST` | `mall.* /api/v2/voucher_wallet/get_native_homepage` | Shopee API - Dữ liệu trang chủ gốc trên ứng dụng Android |
| 79 | `get_product_clip_tips` | `POST` | `mall.* /api/v2/voucher_wallet/get_product_clip_tips` | Shopee API - Gợi ý mẹo tạo Video sản phẩm (Clip Tips) |
| 80 | `get_retreat_cards` | `POST` | `mall.* /api/v2/voucher_wallet/get_retreat_cards` | Shopee API - Thẻ gợi ý giữ chân người dùng trên trang chủ |
| 81 | `search_by_image` | `POST` | `mall.* /api/v2/voucher_wallet/search_by_image` | Shopee API - Tìm kiếm sản phẩm Shopee bằng Hình ảnh (Image Search — URL / Base64 / Image ID) |
| 82 | `search_by_image_binary` | `POST` | `mall.* /api/v2/voucher_wallet/search_by_image_binary` | Shopee API - Tìm kiếm sản phẩm bằng Hình ảnh — Tải lên trực tiếp file ảnh (Multipart / Binary) |
| 83 | `search_hint` | `GET` | `mall.* /api/v2/voucher_wallet/search_hint` | Shopee API - Từ khóa gợi ý trên thanh tìm kiếm |
| 84 | `search_item_for_clip` | `POST` | `mall.* /api/v2/voucher_wallet/search_item_for_clip` | Shopee API - Tìm sản phẩm gắn vào Shopee Video |
| 85 | `search_items` | `GET` | `mall.* /api/v2/voucher_wallet/search_items` | Shopee API - Tìm kiếm sản phẩm toàn sàn Shopee |
| 86 | `search_mention` | `GET` | `mall.* /api/v2/voucher_wallet/search_mention` | Shopee API - Tìm kiếm tài khoản để gắn thẻ (@mention) |
| 87 | `search_mention_default` | `GET` | `mall.* /api/v2/voucher_wallet/search_mention_default` | Shopee API - Danh sách gợi ý gắn thẻ (@mention) mặc định |
| 88 | `search_my_customer` | `GET` | `mall.* /api/v2/voucher_wallet/search_my_customer` | Shopee API - Tìm kiếm khách hàng của Shop |
| 89 | `search_pre_load` | `GET` | `mall.* /api/v2/voucher_wallet/search_pre_load` | Shopee API - Dữ liệu tải trước khi mở tìm kiếm |
| 90 | `search_suggestions` | `GET` | `mall.* /api/v2/voucher_wallet/search_suggestions` | Shopee API - Gợi ý từ khóa tìm kiếm |
| 91 | `search_user_brief` | `GET` | `mall.* /api/v2/voucher_wallet/search_user_brief` | Shopee API - Tóm tắt hồ sơ người dùng tìm kiếm |
| 92 | `set_item_comparison_suggestion_as_clicked` | `POST` | `mall.* /api/v2/voucher_wallet/set_item_comparison_suggestion_as_clicked` | Shopee API - Đánh dấu đã xem gợi ý so sánh sản phẩm |
| 93 | `set_phone_reminder` | `POST` | `mall.* /api/v2/voucher_wallet/set_phone_reminder` | Shopee API - Đặt lịch nhắc nhở sự kiện trên điện thoại |
| 94 | `set_restock_reminder` | `POST` | `mall.* /api/v2/voucher_wallet/set_restock_reminder` | Shopee API - Đặt nhắc nhở khi có hàng lại |
| 95 | `trigger_recommend_item_list` | `POST` | `mall.* /api/v2/voucher_wallet/trigger_recommend_item_list` | Shopee API - Kích hoạt làm mới danh sách sản phẩm gợi ý |
| 96 | `unisearch` | `POST` | `mall.* /api/v2/voucher_wallet/unisearch` | Shopee API - Tìm kiếm hợp nhất (Unisearch WAF-Free) |
## Cửa hàng (Shop)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 97 | `get_shop_detail` | `GET` | `mall.* /api/v4/get_shop_detail` | Shopee API - Thông tin chi tiết cửa hàng (Shop Detail) |
| 98 | `get_shop_detail_via_chat` | `GET` | `mall.* /api/v4/get_shop_detail_via_chat` | Shopee API - Thông tin cửa hàng qua cổng Chat (WAF-Free) |
| 99 | `get_shop_extra_data` | `POST` | `mall.* /api/v4/get_shop_extra_data` | Shopee API - Chỉ số hoạt động mở rộng của Shop |
| 100 | `get_shop_flash_sale` | `GET` | `mall.* /api/v4/get_shop_flash_sale` | Shopee API - Chương trình Flash Sale của Shop |
| 101 | `get_shop_info` | `POST` | `mall.* /api/v4/get_shop_info` | Shopee API - Thông tin cơ bản của Shop |
| 102 | `get_shop_metrics` | `GET` | `mall.* /api/v4/get_shop_metrics` | Shopee API - Chỉ số hoạt động & tương tác của Shop |
| 103 | `get_shop_products` | `GET` | `mall.* /api/v4/get_shop_products` | Shopee API - Danh sách sản phẩm của Shop |
| 104 | `get_shop_ratings_new` | `GET` | `mall.* /api/v4/get_shop_ratings_new` | Shopee API - Lấy thông tin shop ratings new |
| 105 | `get_shop_sensitive` | `GET` | `mall.* /api/v4/get_shop_sensitive` | Shopee API - Kiểm tra cờ nhạy cảm hoặc hạn chế của Shop |
| 106 | `get_shop_tab` | `GET` | `mall.* /api/v4/get_shop_tab` | Shopee API - Cấu hình các tab trang chủ Shop |
| 107 | `get_shop_user_detail` | `GET` | `mall.* /api/v4/get_shop_user_detail` | Shopee API - Lấy thông tin shop user detail |
| 108 | `rcmd_items` | `GET` | `mall.* /api/v4/rcmd_items` | Shopee API - Danh sách sản phẩm gợi ý (Recommend) |
## Giỏ hàng (Cart)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 109 | `cart_get` | `GET` | `mall.* /api/v4/cart/cart_get` | Shopee API - Xem chi tiết giỏ hàng |
| 110 | `cart_recommend` | `GET` | `mall.* /api/v4/cart/cart_recommend` | Shopee API - Sản phẩm gợi ý trong giỏ hàng |
| 111 | `cart_remove` | `POST` | `mall.* /api/v4/cart/cart_remove` | Shopee API - Xóa sản phẩm khỏi giỏ hàng |
| 112 | `cart_update` | `POST` | `mall.* /api/v4/cart/cart_update` | Shopee API - Cập nhật số lượng & phân loại trong giỏ hàng |
| 113 | `checkout` | `POST` | `mall.* /api/v4/cart/checkout` | Shopee API - Khởi tạo luồng thanh toán giỏ hàng |
| 114 | `get_cart_item_count` | `GET` | `mall.* /api/v4/cart/get_cart_item_count` | Shopee API - Tổng số lượng sản phẩm trong giỏ hàng |
| 115 | `get_shop_order` | `POST` | `mall.* /api/v4/cart/get_shop_order` | Shopee API - Tóm tắt giỏ hàng & đơn hàng theo Shop |
| 116 | `validate_checkout` | `POST` | `mall.* /api/v4/cart/validate_checkout` | Shopee API - Kiểm tra hợp lệ giỏ hàng trước thanh toán |
## Thanh toán & Đặt hàng

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 117 | `add_to_cart` | `POST` | `mall.* /api/v4/cart/add_to_cart` | Shopee API - Thêm sản phẩm vào giỏ hàng |
| 118 | `checkout_detail` | `POST` | `mall.* /api/v4/checkout/checkout_detail` | Shopee API - Chi tiết phiên thanh toán |
| 119 | `checkout_get` | `POST` | `mall.* /api/v4/checkout/checkout_get` | Shopee API - Tính toán chi phí thanh toán (Checkout) |
| 120 | `checkout_get_quick` | `POST` | `mall.* /api/v4/checkout/checkout_get_quick` | Shopee API - Tính nhanh chi phí mua ngay (Quick Checkout) |
| 121 | `get_checkout_list_by_id_list` | `POST` | `mall.* /api/v4/checkout/get_checkout_list_by_id_list` | Shopee API - Danh sách phiên thanh toán theo ID |
| 122 | `place_order` | `POST` | `mall.* /api/v4/checkout/place_order` | Shopee API - Đặt hàng (Place Order) |
## Đơn hàng (Người mua)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 123 | `cancel_order` | `POST` | `mall.* /api/v4/order/cancel_order` | Shopee API - Gửi yêu cầu hủy đơn hàng |
| 124 | `confirm_order_receive` | `POST` | `mall.* /api/v4/order/confirm_order_receive` | Shopee API - Xác nhận đã nhận được hàng |
| 125 | `get_buyer_order_list_by_ids` | `POST` | `mall.* /api/v4/order/get_buyer_order_list_by_ids` | Shopee API - Chi tiết danh sách đơn mua theo danh sách Order ID (App API) |
| 126 | `get_buyer_orders_via_chat` | `GET` | `mall.* /api/v4/order/get_buyer_orders_via_chat` | Shopee API - Danh sách đơn hàng qua cổng Chat (WAF-Free) |
| 127 | `get_cancel_order_info` | `GET` | `mall.* /api/v4/order/get_cancel_order_info` | Shopee API - Thông tin điều kiện hủy đơn hàng |
| 128 | `get_division_hierarchy_by_geo` | `GET` | `mall.* /api/v4/order/get_division_hierarchy_by_geo` | Shopee API - Phân cấp địa giới hành chính theo tọa độ GPS |
| 129 | `get_order_detail` | `GET` | `mall.* /api/v4/order/get_order_detail` | Shopee API - Chi tiết đơn hàng |
| 130 | `get_order_detail_via_chat` | `POST` | `mall.* /api/v4/order/get_order_detail_via_chat` | Shopee API - Chi tiết đơn hàng qua cổng Chat (WAF-Free) |
| 131 | `get_order_list` | `GET` | `mall.* /api/v4/order/get_order_list` | Shopee API - Danh sách đơn hàng của người mua |
| 132 | `get_order_meta` | `GET` | `mall.* /api/v4/order/get_order_meta` | Shopee API - Siêu dữ liệu đơn hàng (Order Meta) |
| 133 | `get_order_status_bar` | `GET` | `mall.* /api/v4/order/get_order_status_bar` | Shopee API - Số lượng đơn hàng theo từng trạng thái |
| 134 | `get_package_detail_v2` | `GET` | `mall.* /api/v4/order/get_package_detail_v2` | Shopee API - Chi tiết kiện hàng & vận chuyển |
| 135 | `get_prescription_check_list` | `GET` | `mall.* /api/v4/order/get_prescription_check_list` | Shopee API - Danh sách kiểm tra đơn thuốc |
| 136 | `get_purchased_orders_detail` | `POST` | `mall.* /api/v4/order/get_purchased_orders_detail` | Shopee API - Lấy chi tiết toàn bộ đơn hàng đã mua bằng Cookie / SPC_ST (App API) |
| 137 | `get_shipping_tracking_info` | `GET` | `mall.* /api/v4/order/get_shipping_tracking_info` | Shopee API - Hành trình vận đơn & định vị giao hàng |
| 138 | `search_buyer_order_list` | `POST` | `mall.* /api/v4/order/search_buyer_order_list` | Shopee API - Tìm kiếm đơn hàng đã mua |
## Kênh Người bán (Seller)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 139 | `get_orders_for_seller_view` | `POST` | `seller.* /api/v3/get_orders_for_seller_view` | Shopee API - Xem đơn hàng dưới góc độ Người bán |
| 140 | `get_seller_info` | `GET` | `seller.* /api/v3/get_seller_info` | Shopee API - Trạng thái Kênh Người Bán của tài khoản |
| 141 | `get_seller_order_list` | `POST` | `seller.* /api/v3/get_seller_order_list` | Shopee API - Danh sách đơn hàng dành cho Người bán |
| 142 | `get_seller_orders_by_ids` | `POST` | `seller.* /api/v3/get_seller_orders_by_ids` | Shopee API - Tra cứu đơn hàng Người bán theo danh sách ID |
| 143 | `get_workbench_items` | `POST` | `seller.* /api/v3/get_workbench_items` | Shopee API - Danh sách sản phẩm trên Bàn làm việc Người bán |
| 144 | `get_workbench_order` | `GET` | `seller.* /api/v3/get_workbench_order` | Shopee API - Tra cứu đơn hàng trên Bàn làm việc Người bán |
## Upload Video, Ảnh & Shopee Video

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 145 | `check_video_caption` | `POST` | `sv.* /api/v2/video/check_video_caption` | Shopee API - Kiểm tra nội dung chú thích Shopee Video (Content Check) |
| 146 | `get_video_creator_profile` | `GET` | `sv.* /api/v2/video/get_video_creator_profile` | Shopee API - Hồ sơ nhà sáng tạo Shopee Video & Quyền đăng bài |
| 147 | `notify_image_upload` | `POST` | `mall.* /api/v4/notify_image_upload` | Shopee API - Xác nhận hoàn tất tải lên Hình ảnh (Image Notify) |
| 148 | `precheck_video_post` | `POST` | `sv.* /api/v2/video/precheck_video_post` | Shopee API - Kiểm duyệt bài đăng Shopee Video trước xuất bản (Post Precheck) |
| 149 | `precheck_video_text` | `POST` | `sv.* /api/v2/video/precheck_video_text` | Shopee API - Kiểm duyệt từ khóa nhạy cảm trong văn bản Video (Text Precheck) |
| 150 | `preupload_file` | `POST` | `mall.* /api/v4/preupload_file` | Shopee API - Khởi tạo phiên tải lên Tệp tin S3 (File Preupload) |
| 151 | `preupload_image` | `POST` | `mall.* /api/v4/preupload_image` | Shopee API - Khởi tạo phiên tải lên Hình ảnh (Image Preupload) |
| 152 | `preupload_video` | `POST` | `sv.* /api/v2/video/preupload_video` | Shopee API - Khởi tạo phiên tải lên Video (VOD Preupload) |
| 153 | `publish_video_post` | `POST` | `sv.* /api/v2/video/publish_video_post` | Shopee API - Xuất bản bài đăng Shopee Video (Post Create) |
| 154 | `recommend_video_hashtags` | `GET` | `sv.* /api/v2/video/recommend_video_hashtags` | Shopee API - Gợi ý Hashtag xu hướng cho Shopee Video |
| 155 | `report_video_upload` | `POST` | `sv.* /api/v2/video/report_video_upload` | Shopee API - Báo cáo hoàn tất tải lên Video (VOD Report Upload) |
| 156 | `upload_and_publish_video` | `POST` | `sv.* /api/v2/video/upload_and_publish_video` | Shopee API - Tải Video + Ảnh bìa & Đăng bài lên Shopee Video |
| 157 | `upload_generic_file` | `POST` | `mall.* /api/v4/upload_generic_file` | Shopee API - Tải Tệp tin đa năng lên kho lưu trữ Shopee S3 (USS) |
| 158 | `upload_image` | `POST` | `mall.* /api/v4/upload_image` | Shopee API - Tải Hình ảnh (JPEG/PNG) lên hệ thống Shopee CDN |
| 159 | `upload_image_binary` | `POST` | `mall.* /api/v4/upload_image_binary` | Shopee API - Tải file Hình ảnh nhị phân trực tiếp (Multipart / Binary) |
| 160 | `upload_video` | `POST` | `sv.* /api/v2/video/upload_video` | Shopee API - Tải Video MP4 lên hệ thống Shopee VOD |
| 161 | `upload_video_binary` | `POST` | `sv.* /api/v2/video/upload_video_binary` | Shopee API - Tải file Video MP4 nhị phân trực tiếp (Multipart / Binary) |
## Mã giảm giá & Shopee Xu

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 162 | `chat_get_angbao_details` | `POST` | `mall.* /api/v4/chat/chat_get_angbao_details` | Shopee API - Chi tiết lì xì (Angbao) trong Chat |
| 163 | `chat_get_coin_transfer_details` | `POST` | `mall.* /api/v4/chat/chat_get_coin_transfer_details` | Shopee API - Chi tiết chuyển Shopee Xu trong Chat |
| 164 | `claim_voucher` | `POST` | `mall.* /api/v2/voucher_wallet/claim_voucher` | Shopee API - Lưu mã giảm giá vào kho Voucher |
| 165 | `get_all_vouchers` | `POST` | `mall.* /api/v2/voucher_wallet/get_all_vouchers` | Shopee API - Danh sách toàn bộ mã giảm giá trong Kho Voucher |
| 166 | `get_max_coins_by_order_id` | `POST` | `mall.* /api/v4/order/get_max_coins_by_order_id` | Shopee API - Số Shopee Xu tối đa theo đơn hàng |
| 167 | `get_seller_discount_info` | `POST` | `mall.* /api/v2/voucher_wallet/get_seller_discount_info` | Shopee API - Thông tin chương trình giảm giá của Người bán |
| 168 | `get_seller_order_detail_chat` | `POST` | `mall.* /api/v4/order/get_seller_order_detail_chat` | Shopee API - Chi tiết đơn hàng Người bán trong Chat |
| 169 | `get_voucher` | `POST` | `mall.* /api/v2/voucher_wallet/get_voucher` | Shopee API - Thông tin mã giảm giá (Voucher) |
| 170 | `reward_event_report` | `POST` | `mall.* /api/v2/voucher_wallet/reward_event_report` | Shopee API - Báo cáo sự kiện nhận thưởng Xu |
| 171 | `save_vouchers` | `POST` | `mall.* /api/v2/voucher_wallet/save_vouchers` | Shopee API - Lưu hàng loạt mã giảm giá |
## Tin nhắn Shopee Chat

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 172 | `block_chat_ads` | `POST` | `mall.* /api/v4/chat/block_chat_ads` | Shopee API - Chặn tin nhắn quảng cáo (Broadcast Ads) trong Chat |
| 173 | `block_chat_user` | `POST` | `mall.* /api/v4/chat/block_chat_user` | Shopee API - Chặn hoặc bỏ chặn người dùng trong Shopee Chat |
| 174 | `bot_event_report` | `POST` | `mall.* /api/v4/chat/bot_event_report` | Shopee API - Báo cáo sự kiện tương tác Chatbot |
| 175 | `cancel_choice_queue` | `POST` | `mall.* /api/v4/chat/cancel_choice_queue` | Shopee API - Hủy hàng đợi kết nối nhân viên tư vấn Choice |
| 176 | `check_and_refresh_chat_message_button_status` | `POST` | `mall.* /api/v4/chat/check_and_refresh_chat_message_button_status` | Shopee API - Làm mới trạng thái nút bấm trên thẻ tin nhắn |
| 177 | `check_broadcast_whitelist` | `POST` | `mall.* /api/v4/chat/check_broadcast_whitelist` | Shopee API - Kiểm tra quyền gửi tin nhắn quảng bá (Broadcast) |
| 178 | `check_modify_csat` | `POST` | `mall.* /api/v4/chat/check_modify_csat` | Shopee API - Kiểm tra quyền chỉnh sửa đánh giá CSAT |
| 179 | `check_user_blocked` | `POST` | `mall.* /api/v4/chat/check_user_blocked` | Shopee API - Kiểm tra trạng thái chặn người dùng trong Chat |
| 180 | `clear_conversation` | `POST` | `mall.* /api/v4/chat/clear_conversation` | Shopee API - Xóa lịch sử cuộc trò chuyện |
| 181 | `delete_chat_message` | `POST` | `mall.* /api/v4/chat/delete_chat_message` | Shopee API - Thu hồi hoặc xóa tin nhắn trong Chat |
| 182 | `detect_measurement_intention` | `POST` | `mall.* /api/v4/chat/detect_measurement_intention` | Shopee API - Nhận diện ý định hỏi tư vấn chiều cao/cân nặng/size |
| 183 | `evaluate_csat` | `POST` | `mall.* /api/v4/chat/evaluate_csat` | Shopee API - Gửi đánh giá mức độ hài lòng khách hàng (CSAT) |
| 184 | `expedite_order_delivery` | `POST` | `live.* /api/v1/expedite_order_delivery` | Shopee API - Gửi yêu cầu hối giao hàng nhanh trong Chat |
| 185 | `get_auto_reply` | `POST` | `mall.* /api/v4/chat/get_auto_reply` | Shopee API - Cấu hình tin nhắn trả lời tự động |
| 186 | `get_banner_info` | `POST` | `mall.* /api/v4/chat/get_banner_info` | Shopee API - Thông tin biểu ngữ (Banner) trong khung Chat |
| 187 | `get_bot_global_config` | `GET` | `mall.* /api/v4/chat/get_bot_global_config` | Shopee API - Cấu hình toàn cục Chatbot tự động |
| 188 | `get_chat_global_config` | `GET` | `mall.* /api/v4/chat/get_chat_global_config` | Shopee API - Cấu hình toàn cục hệ thống Chat |
| 189 | `get_chat_image_config` | `POST` | `mall.* /api/v4/chat/get_chat_image_config` | Shopee API - Cấu hình giới hạn gửi hình ảnh trong Chat |
| 190 | `get_chat_quick_reply` | `POST` | `mall.* /api/v4/chat/get_chat_quick_reply` | Shopee API - Danh sách tin nhắn phản hồi nhanh |
| 191 | `get_chat_settings` | `GET` | `mall.* /api/v4/chat/get_chat_settings` | Shopee API - Cài đặt tính năng Chat |
| 192 | `get_chat_unread_count` | `POST` | `mall.* /api/v4/chat/get_chat_unread_count` | Shopee API - Số tin nhắn Chat chưa đọc |
| 193 | `get_chat_video_config` | `POST` | `sv.* /api/v2/video/get_chat_video_config` | Shopee API - Cấu hình gửi Video trong Chat |
| 194 | `get_cleanup_rule` | `POST` | `mall.* /api/v4/chat/get_cleanup_rule` | Shopee API - Quy tắc tự động dọn dẹp bộ nhớ đệm Chat |
| 195 | `get_conv_attributes_by_filters` | `POST` | `mall.* /api/v4/chat/get_conv_attributes_by_filters` | Shopee API - Lọc thuộc tính hội thoại theo bộ lọc |
| 196 | `get_conv_attributes_by_ids` | `POST` | `mall.* /api/v4/chat/get_conv_attributes_by_ids` | Shopee API - Lấy thuộc tính hội thoại theo danh sách ID |
| 197 | `get_conv_msg_status` | `POST` | `mall.* /api/v4/chat/get_conv_msg_status` | Shopee API - Kiểm tra trạng thái đọc/gửi tin nhắn trong hội thoại |
| 198 | `get_conversation_id_by_entry` | `POST` | `mall.* /api/v4/chat/get_conversation_id_by_entry` | Shopee API - Tra cứu hoặc khởi tạo ID hội thoại theo Shop |
| 199 | `get_conversation_list` | `GET` | `mall.* /api/v4/chat/get_conversation_list` | Shopee API - Danh sách cuộc trò chuyện (Hộp thư) |
| 200 | `get_conversation_list_by_ids` | `POST` | `mall.* /api/v4/chat/get_conversation_list_by_ids` | Shopee API - Chi tiết cuộc trò chuyện theo danh sách ID |
| 201 | `get_csat_batch_by_ids` | `POST` | `mall.* /api/v4/chat/get_csat_batch_by_ids` | Shopee API - Truy vấn hàng loạt phiếu đánh giá CSAT |
| 202 | `get_faq_session` | `POST` | `mall.* /api/v4/chat/get_faq_session` | Shopee API - Phiên hỗ trợ câu hỏi thường gặp (FAQ Bot) |
| 203 | `get_live_streaming_session` | `POST` | `live.* /api/v1/get_live_streaming_session` | Shopee API - Phiên Livestream đang diễn ra trong Chat |
| 204 | `get_logistics_related_orders` | `POST` | `mall.* /api/v4/chat/get_logistics_related_orders` | Shopee API - Danh sách đơn hàng liên quan vận chuyển trong Chat |
| 205 | `get_media_msg_id` | `POST` | `mall.* /api/v4/chat/get_media_msg_id` | Shopee API - Danh sách ID tin nhắn ảnh/video trong hội thoại |
| 206 | `get_media_msg_id_around` | `POST` | `mall.* /api/v4/chat/get_media_msg_id_around` | Shopee API - Lấy tin nhắn ảnh/video xung quanh một tin nhắn |
| 207 | `get_message_contents` | `POST` | `mall.* /api/v4/chat/get_message_contents` | Shopee API - Nội dung chi tiết tin nhắn |
| 208 | `get_message_ids` | `POST` | `mall.* /api/v4/chat/get_message_ids` | Shopee API - Lấy danh sách ID tin nhắn của một cuộc hội thoại |
| 209 | `get_offer_count` | `POST` | `mall.* /api/v4/chat/get_offer_count` | Shopee API - Số lượng đề nghị trả giá (Offer) |
| 210 | `get_order_return_status_list` | `POST` | `mall.* /api/v4/chat/get_order_return_status_list` | Shopee API - Trạng thái trả hàng/hoàn tiền của danh sách đơn |
| 211 | `get_pdp_entry_data` | `POST` | `mall.* /api/v4/chat/get_pdp_entry_data` | Shopee API - Dữ liệu nút Chat trên trang sản phẩm |
| 212 | `get_pinned_conversations` | `GET` | `mall.* /api/v4/chat/get_pinned_conversations` | Shopee API - Danh sách hội thoại đã ghim |
| 213 | `get_rcmd_reply` | `POST` | `mall.* /api/v4/chat/get_rcmd_reply` | Shopee API - Lấy câu trả lời thông minh gợi ý trong Chat |
| 214 | `get_recommend_questions` | `POST` | `mall.* /api/v4/chat/get_recommend_questions` | Shopee API - Danh sách câu hỏi gợi ý khi bắt đầu Chat với Shop |
| 215 | `get_redirection_config` | `POST` | `mall.* /api/v4/chat/get_redirection_config` | Shopee API - Cấu hình điều hướng cuộc trò chuyện |
| 216 | `get_rr_eligible_orders` | `POST` | `mall.* /api/v4/chat/get_rr_eligible_orders` | Shopee API - Danh sách đơn hàng đủ điều kiện Trả hàng/Hoàn tiền |
| 217 | `get_toggle_status` | `POST` | `mall.* /api/v4/chat/get_toggle_status` | Shopee API - Trạng thái bật/tắt tính năng Chat |
| 218 | `get_tool_shortcuts` | `POST` | `mall.* /api/v4/chat/get_tool_shortcuts` | Shopee API - Danh sách phím tắt công cụ trong khung Chat |
| 219 | `get_updated_conversation` | `GET` | `mall.* /api/v4/chat/get_updated_conversation` | Shopee API - Danh sách hội thoại vừa cập nhật |
| 220 | `get_updated_message` | `POST` | `mall.* /api/v4/chat/get_updated_message` | Shopee API - Đồng bộ các tin nhắn vừa được cập nhật |
| 221 | `get_user_active_feedback_entrance` | `POST` | `mall.* /api/v4/chat/get_user_active_feedback_entrance` | Shopee API - Kiểm tra hiển thị cổng đánh giá hỗ trợ trong Chat |
| 222 | `get_user_last_seen` | `POST` | `mall.* /api/v4/chat/get_user_last_seen` | Shopee API - Kiểm tra trạng thái hoạt động (Online / Last Seen) |
| 223 | `list_unread_convs_by_ids` | `POST` | `mall.* /api/v4/chat/list_unread_convs_by_ids` | Shopee API - Kiểm tra trạng thái chưa đọc theo danh sách ID hội thoại |
| 224 | `list_unread_convs_by_timestamp` | `POST` | `mall.* /api/v4/chat/list_unread_convs_by_timestamp` | Shopee API - Danh sách hội thoại chưa đọc theo thời gian |
| 225 | `list_unreplied_convs_by_timestamp` | `POST` | `mall.* /api/v4/chat/list_unreplied_convs_by_timestamp` | Shopee API - Danh sách hội thoại chưa phản hồi theo thời gian |
| 226 | `load_message_ids_for_conversations` | `POST` | `mall.* /api/v4/chat/load_message_ids_for_conversations` | Shopee API - Tải danh sách ID tin nhắn của hội thoại |
| 227 | `mute_conversation` | `POST` | `mall.* /api/v4/chat/mute_conversation` | Shopee API - Tắt thông báo cuộc trò chuyện |
| 228 | `on_click_customer_service_entrance` | `POST` | `mall.* /api/v4/chat/on_click_customer_service_entrance` | Shopee API - Sự kiện bấm nút chuyển sang nhân viên CSKH |
| 229 | `on_enter_chatlist` | `POST` | `mall.* /api/v4/chat/on_enter_chatlist` | Shopee API - Sự kiện mở danh sách hộp thư Chat |
| 230 | `on_enter_conversation` | `POST` | `mall.* /api/v4/chat/on_enter_conversation` | Shopee API - Sự kiện mở màn hình cuộc trò chuyện |
| 231 | `on_exit_conversation` | `POST` | `mall.* /api/v4/chat/on_exit_conversation` | Shopee API - Sự kiện rời khỏi màn hình cuộc trò chuyện |
| 232 | `on_messages_received` | `POST` | `mall.* /api/v4/chat/on_messages_received` | Shopee API - Xác nhận thiết bị đã nhận được tin nhắn |
| 233 | `on_user_transfer_to_online_status` | `POST` | `mall.* /api/v4/chat/on_user_transfer_to_online_status` | Shopee API - Sự kiện chuyển sang hàng đợi nhân viên trực tuyến |
| 234 | `pin_conversation` | `POST` | `mall.* /api/v4/chat/pin_conversation` | Shopee API - Ghim cuộc trò chuyện lên đầu hộp thư |
| 235 | `read_conversation` | `POST` | `mall.* /api/v4/chat/read_conversation` | Shopee API - Đánh dấu đã đọc cuộc trò chuyện |
| 236 | `report_cleanup_result` | `POST` | `mall.* /api/v4/chat/report_cleanup_result` | Shopee API - Báo cáo kết quả dọn dẹp dữ liệu Chat |
| 237 | `report_faq_bot` | `POST` | `mall.* /api/v4/chat/report_faq_bot` | Shopee API - Báo cáo sự kiện tương tác với trợ lý FAQ Bot |
| 238 | `report_new_msg_noti` | `POST` | `mall.* /api/v4/chat/report_new_msg_noti` | Shopee API - Xác nhận đã hiển thị thông báo tin nhắn mới |
| 239 | `search_chat_messages` | `POST` | `mall.* /api/v4/chat/search_chat_messages` | Shopee API - Tìm kiếm lịch sử tin nhắn trong hộp thư |
| 240 | `send_chat_message` | `POST` | `mall.* /api/v4/chat/send_chat_message` | Shopee API - Gửi tin nhắn Chat trực tiếp (HTTP Native) |
| 241 | `send_logistics_card` | `POST` | `mall.* /api/v4/chat/send_logistics_card` | Shopee API - Gửi thẻ thông tin vận chuyển vào cuộc trò chuyện |
| 242 | `set_faq_state` | `POST` | `mall.* /api/v4/chat/set_faq_state` | Shopee API - Cập nhật trạng thái phiên hỗ trợ FAQ Bot |
| 243 | `set_faq_toggle` | `POST` | `mall.* /api/v4/chat/set_faq_toggle` | Shopee API - Bật hoặc tắt trợ lý trả lời tự động (FAQ Bot) |
| 244 | `set_follow_up_question_as_clicked` | `POST` | `mall.* /api/v4/chat/set_follow_up_question_as_clicked` | Shopee API - Đánh dấu đã bấm vào câu hỏi gợi ý tiếp theo |
| 245 | `set_typing_status` | `POST` | `mall.* /api/v4/chat/set_typing_status` | Shopee API - Gửi trạng thái đang nhập tin nhắn (Typing) |
| 246 | `set_user_active_feedback` | `POST` | `mall.* /api/v4/chat/set_user_active_feedback` | Shopee API - Gửi điểm phản hồi chất lượng hỗ trợ khách hàng |
| 247 | `submit_translation_feedback` | `POST` | `mall.* /api/v4/chat/submit_translation_feedback` | Shopee API - Gửi đánh giá chất lượng bản dịch tin nhắn |
| 248 | `thumb_message` | `POST` | `mall.* /api/v4/chat/thumb_message` | Shopee API - Thả cảm xúc (Thích / Không thích) cho tin nhắn |
| 249 | `unmute_conversation` | `POST` | `mall.* /api/v4/chat/unmute_conversation` | Shopee API - Bật lại thông báo cuộc trò chuyện |
| 250 | `unpin_conversation` | `POST` | `mall.* /api/v4/chat/unpin_conversation` | Shopee API - Bỏ ghim cuộc trò chuyện |
| 251 | `unread_conversation` | `POST` | `mall.* /api/v4/chat/unread_conversation` | Shopee API - Đánh dấu chưa đọc cuộc trò chuyện |
| 252 | `vchat_guide` | `POST` | `mall.* /api/v4/chat/vchat_guide` | Shopee API - Hướng dẫn sử dụng tính năng Video Chat |
| 253 | `virtualcall_create_session` | `POST` | `mall.* /api/v4/chat/virtualcall_create_session` | Shopee API - Khởi tạo phiên gọi tổng đài CSKH (VirtualCall) |
| 254 | `virtualcall_get_config` | `GET` | `mall.* /api/v4/chat/virtualcall_get_config` | Shopee API - Cấu hình hệ thống gọi thoại tổng đài CSKH |
| 255 | `virtualcall_get_session` | `GET` | `mall.* /api/v4/chat/virtualcall_get_session` | Shopee API - Thông tin phiên gọi tổng đài CSKH |
| 256 | `virtualcall_poll_msgs` | `GET` | `mall.* /api/v4/chat/virtualcall_poll_msgs` | Shopee API - Lấy tin nhắn tín hiệu trong phiên gọi CSKH |
| 257 | `virtualcall_user_event` | `POST` | `mall.* /api/v4/chat/virtualcall_user_event` | Shopee API - Gửi sự kiện thao tác trong cuộc gọi CSKH |
| 258 | `virtualcall_user_join` | `POST` | `mall.* /api/v4/chat/virtualcall_user_join` | Shopee API - Tham gia vào phòng gọi tổng đài CSKH |
| 259 | `virtualcall_youme_init` | `GET` | `mall.* /api/v4/chat/virtualcall_youme_init` | Shopee API - Khởi tạo kết nối âm thanh YouMe cho cuộc gọi CSKH |
## Tài khoản & Đăng nhập

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 260 | `accept_tos_consent` | `POST` | `mall.* /api/v4/accept_tos_consent` | Shopee API - Xác nhận đồng ý Điều khoản dịch vụ |
| 261 | `add_email_contact_list` | `POST` | `mall.* /api/v4/add_email_contact_list` | Shopee API - Đồng bộ danh bạ liên hệ Email |
| 262 | `add_facebook_contact_list` | `POST` | `mall.* /api/v4/add_facebook_contact_list` | Shopee API - Đồng bộ danh sách bạn bè từ Facebook |
| 263 | `add_phone_contact_list` | `POST` | `mall.* /api/v4/add_phone_contact_list` | Shopee API - Đồng bộ danh bạ số điện thoại |
| 264 | `block_account_user` | `POST` | `mall.* /api/v4/block_account_user` | Shopee API - Chặn hoặc bỏ chặn người dùng trên hệ thống |
| 265 | `can_set_new_phone` | `GET` | `mall.* /api/v4/can_set_new_phone` | Shopee API - Kiểm tra quyền đổi số điện thoại mới |
| 266 | `check_line_reauth` | `POST` | `mall.* /api/v4/check_line_reauth` | Shopee API - Kiểm tra trạng thái xác thực lại liên kết LINE |
| 267 | `check_qr_status` | `GET` | `mall.* /api/v4/check_qr_status` | Shopee API - Kiểm tra trạng thái quét mã QR đăng nhập |
| 268 | `check_tos_consent` | `GET` | `mall.* /api/v4/check_tos_consent` | Shopee API - Kiểm tra trạng thái chấp thuận Điều khoản dịch vụ |
| 269 | `check_unbind_phone_by_vcode` | `POST` | `mall.* /api/v4/check_unbind_phone_by_vcode` | Shopee API - Kiểm tra điều kiện hủy liên kết SĐT bằng mã OTP |
| 270 | `check_whatsapp_url` | `POST` | `mall.* /api/v4/check_whatsapp_url` | Shopee API - Kiểm tra liên kết xác thực qua WhatsApp |
| 271 | `delete_all_contacts` | `POST` | `mall.* /api/v4/delete_all_contacts` | Shopee API - Xóa toàn bộ danh bạ đã đồng bộ |
| 272 | `delete_email_contact_list` | `POST` | `mall.* /api/v4/delete_email_contact_list` | Shopee API - Xóa danh sách liên hệ Email đã đồng bộ |
| 273 | `delete_facebook_contact_list` | `POST` | `mall.* /api/v4/delete_facebook_contact_list` | Shopee API - Xóa danh sách liên hệ Facebook đã đồng bộ |
| 274 | `delete_phone_contact_list` | `POST` | `mall.* /api/v4/delete_phone_contact_list` | Shopee API - Xóa danh sách số điện thoại đã đồng bộ |
| 275 | `follow_all_contacts` | `POST` | `mall.* /api/v4/follow_all_contacts` | Shopee API - Tự động theo dõi tất cả bạn bè trong danh bạ |
| 276 | `gen_qr_code` | `GET` | `mall.* /api/v4/gen_qr_code` | Shopee API - Tạo mã QR đăng nhập Shopee |
| 277 | `get_account_info` | `GET` | `mall.* /api/v4/get_account_info` | Shopee API - Thông tin tài khoản đang đăng nhập |
| 278 | `get_account_shopeepay_info` | `GET` | `mall.* /api/v4/get_account_shopeepay_info` | Shopee API - Thông tin liên kết ví ShopeePay |
| 279 | `get_banner_text` | `POST` | `mall.* /api/v4/get_banner_text` | Shopee API - Nội dung thông báo biểu ngữ trên trang tài khoản |
| 280 | `get_block_user_list` | `GET` | `mall.* /api/v4/get_block_user_list` | Shopee API - Danh sách người dùng đang bị chặn |
| 281 | `get_contact_brief_list` | `GET` | `mall.* /api/v4/get_contact_brief_list` | Shopee API - Danh sách tóm tắt danh bạ đã đồng bộ |
| 282 | `get_data_collection_consent_list` | `GET` | `mall.* /api/v4/get_data_collection_consent_list` | Shopee API - Danh sách quyền thu thập dữ liệu cá nhân |
| 283 | `get_drawer_data` | `POST` | `mall.* /api/v4/get_drawer_data` | Shopee API - Dữ liệu thanh điều hướng tài khoản (Drawer) |
| 284 | `get_id_code` | `POST` | `mall.* /api/v4/get_id_code` | Shopee API - Lấy mã định danh tài khoản nội bộ |
| 285 | `get_integration_link_list` | `GET` | `mall.* /api/v4/get_integration_link_list` | Shopee API - Danh sách tài khoản mạng xã hội đã liên kết |
| 286 | `get_me_page` | `GET` | `mall.* /api/v4/get_me_page` | Shopee API - Dữ liệu trang cá nhân (Tab Tôi) |
| 287 | `get_payment_info` | `GET` | `mall.* /api/v4/get_payment_info` | Shopee API - Thông tin phương thức thanh toán |
| 288 | `get_pdpa_consent` | `GET` | `mall.* /api/v4/get_pdpa_consent` | Shopee API - Trạng thái đồng ý bảo vệ dữ liệu cá nhân (PDPA) |
| 289 | `get_phone_validation_list` | `GET` | `mall.* /api/v4/get_phone_validation_list` | Shopee API - Quy tắc định dạng số điện thoại theo quốc gia |
| 290 | `get_privacy_setting_v2` | `GET` | `mall.* /api/v4/get_privacy_setting_v2` | Shopee API - Cài đặt quyền riêng tư của tài khoản |
| 291 | `get_profile_summary` | `GET` | `mall.* /api/v4/get_profile_summary` | Shopee API - Tóm tắt hồ sơ cá nhân |
| 292 | `get_subaccount_status` | `GET` | `mall.* /api/v4/get_subaccount_status` | Shopee API - Trạng thái tài khoản phụ (Sub-account) |
| 293 | `get_tos_urls` | `GET` | `mall.* /api/v4/get_tos_urls` | Shopee API - Danh sách đường dẫn Điều khoản dịch vụ |
| 294 | `get_updated_contact_list` | `GET` | `mall.* /api/v4/get_updated_contact_list` | Shopee API - Danh sách liên hệ cập nhật |
| 295 | `get_user_addresses` | `GET` | `mall.* /api/v4/get_user_addresses` | Shopee API - Danh sách sổ địa chỉ nhận hàng |
| 296 | `get_user_coins` | `GET` | `mall.* /api/v2/voucher_wallet/get_user_coins` | Shopee API - Số dư Shopee Xu của tài khoản |
| 297 | `get_user_login_methods` | `GET` | `mall.* /api/v4/get_user_login_methods` | Shopee API - Phương thức đăng nhập của tài khoản |
| 298 | `get_whatsapp_channel` | `POST` | `mall.* /api/v4/get_whatsapp_channel` | Shopee API - Thông tin kênh thông báo WhatsApp |
| 299 | `hash_password` | `GET` | `mall.* /api/v4/hash_password` | Shopee API - Băm mật khẩu chuẩn Shopee |
| 300 | `is_logged_in` | `GET` | `mall.* /api/v4/is_logged_in` | Shopee API - Kiểm tra trạng thái phiên đăng nhập |
| 301 | `login_by_otp` | `POST` | `mall.* /api/v4/login_by_otp` | Shopee API - Đăng nhập tài khoản bằng mã OTP |
| 302 | `login_by_password` | `POST` | `mall.* /api/v4/login_by_password` | Shopee API - Đăng nhập bằng Tên đăng nhập / SĐT & Mật khẩu |
| 303 | `login_by_qr_token` | `POST` | `mall.* /api/v4/login_by_qr_token` | Shopee API - Đăng nhập bằng mã xác nhận QR Code |
| 304 | `logout` | `POST` | `mall.* /api/v4/logout` | Shopee API - Đăng xuất phiên làm việc hiện tại |
| 305 | `send_otp` | `GET` | `mall.* /api/v4/send_otp` | Shopee API - Gửi mã xác thực OTP qua SMS |
| 306 | `set_account_time` | `POST` | `mall.* /api/v4/set_account_time` | Shopee API - Đồng bộ múi giờ và thời gian tài khoản |
| 307 | `set_pdpa_consent` | `POST` | `mall.* /api/v4/set_pdpa_consent` | Shopee API - Cập nhật đồng ý bảo vệ dữ liệu cá nhân (PDPA) |
| 308 | `set_privacy_setting_v2` | `POST` | `mall.* /api/v4/set_privacy_setting_v2` | Shopee API - Cập nhật thiết lập quyền riêng tư |
| 309 | `unbind_phone_by_vcode` | `POST` | `mall.* /api/v4/unbind_phone_by_vcode` | Shopee API - Hủy liên kết số điện thoại bằng mã OTP |
| 310 | `update_profile` | `POST` | `mall.* /api/v4/update_profile` | Shopee API - Cập nhật thông tin hồ sơ cá nhân |
| 311 | `validate_cpf_number` | `POST` | `mall.* /api/v4/validate_cpf_number` | Shopee API - Kiểm tra định dạng mã định danh KYC/CCCD |
| 312 | `verify_otp` | `POST` | `mall.* /api/v4/verify_otp` | Shopee API - Xác minh mã OTP đã nhận |
## Xác thực & Bảo mật

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 313 | `bind_google` | `POST` | `mall.* /api/v4/bind_google` | Shopee API - Kiểm tra & liên kết tài khoản Google |
| 314 | `check_account_exist` | `POST` | `mall.* /api/v4/check_account_exist` | Shopee API - Kiểm tra sự tồn tại của tài khoản |
| 315 | `check_biometrics_status` | `POST` | `mall.* /api/v4/check_biometrics_status` | Shopee API - Kiểm tra trạng thái sinh trắc học (Vân tay/FaceID) |
| 316 | `diff_auth_user` | `POST` | `mall.* /api/v4/diff_auth_user` | Shopee API - Đối chiếu phiên xác thực người dùng |
| 317 | `disable_biometrics` | `POST` | `mall.* /api/v4/disable_biometrics` | Shopee API - Tắt tính năng đăng nhập sinh trắc học |
| 318 | `enable_biometrics_rs256` | `POST` | `mall.* /api/v4/enable_biometrics_rs256` | Shopee API - Kích hoạt đăng nhập sinh trắc học (RS256) |
| 319 | `get_access_token` | `POST` | `mall.* /api/v4/get_access_token` | Shopee API - Lấy Access Token người dùng |
| 320 | `get_auth_code` | `POST` | `mall.* /api/v4/get_auth_code` | Shopee API - Lấy mã ủy quyền (Auth Code) |
| 321 | `get_login_nonce` | `POST` | `mall.* /api/v4/get_login_nonce` | Shopee API - Lấy mã Nonce phiên đăng nhập |
| 322 | `get_need_force_login` | `GET` | `mall.* /api/v4/get_need_force_login` | Shopee API - Kiểm tra yêu cầu bắt buộc đăng nhập |
| 323 | `init_verify_biometrics` | `POST` | `mall.* /api/v4/init_verify_biometrics` | Shopee API - Khởi tạo phiên xác thực sinh trắc học |
| 324 | `login_by_google` | `POST` | `mall.* /api/v4/login_by_google` | Shopee API - Đăng nhập Shopee bằng tài khoản Google (OAuth2) |
| 325 | `otp_check_whatsapp_registration_status` | `POST` | `mall.* /api/v4/otp_check_whatsapp_registration_status` | Shopee API - Kiểm tra trạng thái đăng ký WhatsApp OTP |
| 326 | `otp_get_settings` | `GET` | `mall.* /api/v4/otp_get_settings` | Shopee API - Cấu hình kênh nhận mã OTP |
| 327 | `pre_logout` | `POST` | `mall.* /api/v4/pre_logout` | Shopee API - Kiểm tra điều kiện trước khi đăng xuất |
| 328 | `reset_password_commit` | `POST` | `mall.* /api/v4/reset_password_commit` | Shopee API - Xác nhận đặt lại mật khẩu mới |
| 329 | `reset_password_init` | `POST` | `mall.* /api/v4/reset_password_init` | Shopee API - Khởi tạo yêu cầu đặt lại mật khẩu |
| 330 | `twitter_access_token` | `POST` | `mall.* /api/v4/twitter_access_token` | Shopee API - Lấy Access Token liên kết Twitter (X) |
| 331 | `twitter_invalidate_access_token` | `POST` | `mall.* /api/v4/twitter_invalidate_access_token` | Shopee API - Hủy liên kết token Twitter (X) |
| 332 | `twitter_post_tweet` | `POST` | `mall.* /api/v4/twitter_post_tweet` | Shopee API - Chia sẻ bài đăng sản phẩm lên Twitter (X) |
| 333 | `twitter_request_token` | `POST` | `mall.* /api/v4/twitter_request_token` | Shopee API - Khởi tạo token yêu cầu liên kết Twitter (X) |
| 334 | `verify_biometrics` | `POST` | `mall.* /api/v4/verify_biometrics` | Shopee API - Xác minh chữ ký sinh trắc học |
| 335 | `verify_passkey_commit` | `POST` | `mall.* /api/v4/verify_passkey_commit` | Shopee API - Hoàn tất xác thực khóa Passkey (FIDO2) |
| 336 | `verify_passkey_init` | `POST` | `mall.* /api/v4/verify_passkey_init` | Shopee API - Khởi tạo xác thực khóa Passkey (FIDO2) |
## Thông báo (Notification)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 337 | `get_action_content_item_card_list` | `POST` | `mall.* /api/v4/get_action_content_item_card_list` | Shopee API - Thẻ sản phẩm đính kèm thông báo (Item Card) |
| 338 | `get_action_content_list` | `POST` | `mall.* /api/v4/get_action_content_list` | Shopee API - Nội dung chi tiết các thông báo |
| 339 | `get_action_id_list` | `POST` | `mall.* /api/v4/get_action_id_list` | Shopee API - Danh sách ID thông báo theo danh mục |
| 340 | `get_activity_list` | `POST` | `mall.* /api/v4/get_activity_list` | Shopee API - Danh sách thông báo hoạt động |
| 341 | `get_bubble_info` | `POST` | `mall.* /api/v4/get_bubble_info` | Shopee API - Thông tin bong bóng thông báo nổi |
| 342 | `get_email_toggle_list` | `GET` | `mall.* /api/v4/get_email_toggle_list` | Shopee API - Danh sách cấu hình nhận thông báo Email |
| 343 | `get_master_toggles` | `GET` | `mall.* /api/v4/get_master_toggles` | Shopee API - Cấu hình công tắc tổng thông báo (Master Toggles) |
| 344 | `get_noti_page` | `POST` | `mall.* /api/v4/get_noti_page` | Shopee API - Nội dung trang thông báo chi tiết |
| 345 | `get_ringtone_configurations` | `POST` | `mall.* /api/v4/get_ringtone_configurations` | Shopee API - Cấu hình âm báo thông báo |
| 346 | `get_unread_count` | `GET` | `mall.* /api/v4/get_unread_count` | Shopee API - Số lượng thông báo chưa đọc |
| 347 | `get_unread_count_by_category` | `POST` | `mall.* /api/v4/get_unread_count_by_category` | Shopee API - Số thông báo chưa đọc theo từng danh mục |
| 348 | `mark_action_cate_list_as_read` | `POST` | `mall.* /api/v4/mark_action_cate_list_as_read` | Shopee API - Đánh dấu đã đọc toàn bộ danh mục thông báo |
| 349 | `mark_action_list_as_read` | `POST` | `mall.* /api/v4/mark_action_list_as_read` | Shopee API - Đánh dấu đã đọc danh sách thông báo theo ID |
| 350 | `mark_bubble_display` | `POST` | `mall.* /api/v4/mark_bubble_display` | Shopee API - Đánh dấu đã hiển thị bong bóng thông báo |
| 351 | `remove_action` | `POST` | `mall.* /api/v4/remove_action` | Shopee API - Xóa một thông báo khỏi hộp thư |
| 352 | `remove_activity` | `POST` | `mall.* /api/v4/remove_activity` | Shopee API - Xóa một hoạt động khỏi danh sách thông báo |
| 353 | `set_email_toggle` | `POST` | `mall.* /api/v4/set_email_toggle` | Shopee API - Bật / tắt nhận thông báo qua Email |
| 354 | `set_live_activity_dismissed` | `POST` | `live.* /api/v1/set_live_activity_dismissed` | Shopee API - Ẩn thông báo hoạt động trực tiếp (Live Activity) |
| 355 | `set_pn_badge` | `POST` | `mall.* /api/v4/set_pn_badge` | Shopee API - Cập nhật số huy hiệu thông báo (Badge) |
## Shopee Live & Video Feed

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 356 | `ban_live_comment_user` | `GET` | `live.* /api/v1/ban_live_comment_user` | Shopee API - ban live comment user |
| 357 | `client_refresh` | `GET` | `live.* /api/v1/client_refresh` | Shopee API - Làm mới cấu hình phiên ứng dụng khách |
| 358 | `comment_shopee_live` | `POST` | `live.* /api/v1/comment_shopee_live` | Shopee API - comment shopee live |
| 359 | `count_creator_affiliate_videos` | `POST` | `affiliate.* /api/v3/count_creator_affiliate_videos` | Shopee API - Đếm & Nghiệm thu Shopee Video Affiliate theo Creator, Thời gian, #Hashtag & Link Sản phẩm |
| 360 | `delete_live_comment` | `GET` | `live.* /api/v1/delete_live_comment` | Shopee API - Xóa live comment |
| 361 | `exit_live_session` | `GET` | `live.* /api/v1/exit_live_session` | Shopee API - exit live session |
| 362 | `generate_video_voucher_token` | `POST` | `sv.* /api/v2/video/generate_video_voucher_token` | Shopee API - Tạo Token Voucher giảm giá độc quyền từ Shopee Video |
| 363 | `get_all_layer_configs` | `GET` | `live.* /api/v1/get_all_layer_configs` | Shopee API - Cấu hình phân luồng thử nghiệm A/B Testing |
| 364 | `get_common_video_timeline` | `POST` | `sv.* /api/v2/video/get_common_video_timeline` | Shopee API - Bảng tin khám phá Shopee Video xu hướng chung |
| 365 | `get_creator_video_profile` | `GET` | `sv.* /api/v2/video/get_creator_video_profile` | Shopee API - Hồ sơ kênh Shopee Video & Mã Affiliate của Creator bất kỳ |
| 366 | `get_creator_video_showcase_products` | `GET` | `sv.* /api/v2/video/get_creator_video_showcase_products` | Shopee API - Danh sách sản phẩm trong Trưng bày Shopee Video của Creator |
| 367 | `get_creator_video_timeline` | `GET` | `sv.* /api/v2/video/get_creator_video_timeline` | Shopee API - Dòng thời gian toàn bộ Shopee Video của Creator (Kèm giỏ hàng & Hashtag) |
| 368 | `get_default_tab_config` | `GET` | `live.* /api/v1/get_default_tab_config` | Shopee API - Cấu hình tab mặc định của Shopee Live & Video |
| 369 | `get_eoy_material` | `GET` | `live.* /api/v1/get_eoy_material` | Shopee API - Tài nguyên sự kiện tổng kết cuối năm (End of Year) |
| 370 | `get_following_video_timeline` | `POST` | `sv.* /api/v2/video/get_following_video_timeline` | Shopee API - Bảng tin Shopee Video từ những người đang theo dõi |
| 371 | `get_foryou_feed` | `GET` | `live.* /api/v1/get_foryou_feed` | Shopee API - Bảng tin gợi ý Video For You |
| 372 | `get_ft_v2` | `GET` | `live.* /api/v1/get_ft_v2` | Shopee API - Cấu hình cờ tính năng (Feature Toggle) cho thiết bị |
| 373 | `get_hashtag_detail` | `GET` | `live.* /api/v1/get_hashtag_detail` | Shopee API - Thống kê tổng số lượng Video & Lượt xem theo #Hashtag Shopee Video |
| 374 | `get_hashtag_videos` | `GET` | `sv.* /api/v2/video/get_hashtag_videos` | Shopee API - Danh sách Shopee Video gắn theo #Hashtag |
| 375 | `get_live_bag_items` | `GET` | `live.* /api/v1/get_live_bag_items` | Shopee API - Lấy thông tin live bag items |
| 376 | `get_live_comments` | `GET` | `live.* /api/v1/get_live_comments` | Shopee API - Lấy thông tin live comments |
| 377 | `get_live_play_urls` | `GET` | `live.* /api/v1/get_live_play_urls` | Shopee API - Lấy thông tin live play urls |
| 378 | `get_live_playlist` | `GET` | `live.* /api/v1/get_live_playlist` | Shopee API - Danh sách phát lại Shopee Live (Replay) |
| 379 | `get_live_session_info` | `GET` | `live.* /api/v1/get_live_session_info` | Shopee API - Thông tin phiên phát sóng Shopee Live |
| 380 | `get_music_videos` | `GET` | `sv.* /api/v2/video/get_music_videos` | Shopee API - Thông tin Nhạc nền & Danh sách Shopee Video theo bài nhạc |
| 381 | `get_my_video_timeline` | `GET` | `sv.* /api/v2/video/get_my_video_timeline` | Shopee API - Danh sách bài đăng Shopee Video trên trang cá nhân / Creator |
| 382 | `get_preload_feed` | `GET` | `live.* /api/v1/get_preload_feed` | Shopee API - Dữ liệu tải sẵn bảng tin Video/Live |
| 383 | `get_product_creator_videos` | `GET` | `sv.* /api/v2/video/get_product_creator_videos` | Shopee API - Danh sách Shopee Video của Creator gắn theo Sản phẩm |
| 384 | `get_short_drama_feed` | `POST` | `live.* /api/v1/get_short_drama_feed` | Shopee API - Bảng tin Phim ngắn Shopee Video Short Drama |
| 385 | `get_speedtest_addr` | `GET` | `live.* /api/v1/get_speedtest_addr` | Shopee API - Danh sách máy chủ đo tốc độ truyền phát Livestream |
| 386 | `get_timeline_friends` | `GET` | `live.* /api/v1/get_timeline_friends` | Shopee API - Bảng tin Shopee Video của bạn bè đang theo dõi |
| 387 | `get_timeline_post` | `GET` | `live.* /api/v1/get_timeline_post` | Shopee API - Chi tiết bài đăng Shopee Feed/Video |
| 388 | `get_timeline_single` | `GET` | `live.* /api/v1/get_timeline_single` | Shopee API - Chi tiết bài đăng đơn lẻ trên dòng thời gian |
| 389 | `get_tob_ft_v2` | `GET` | `live.* /api/v1/get_tob_ft_v2` | Shopee API - Cờ tính năng (Feature Toggle) dành cho Người bán |
| 390 | `get_user_liked_videos` | `GET` | `sv.* /api/v2/video/get_user_liked_videos` | Shopee API - Danh sách Shopee Video đã bấm thích (Liked Videos) |
| 391 | `get_user_most_viewed_videos` | `POST` | `sv.* /api/v2/video/get_user_most_viewed_videos` | Shopee API - Danh sách Shopee Video nhiều lượt xem nhất của Creator / Shop |
| 392 | `get_user_video_history_vv` | `GET` | `sv.* /api/v2/video/get_user_video_history_vv` | Shopee API - Thống kê lịch sử lượt xem Shopee Video (VV) & Danh sách Creator gợi ý |
| 393 | `get_video_comment_replies` | `GET` | `sv.* /api/v2/video/get_video_comment_replies` | Shopee API - Danh sách phản hồi (Reply) của bình luận Shopee Video |
| 394 | `get_video_comments` | `GET` | `sv.* /api/v2/video/get_video_comments` | Shopee API - Danh sách bình luận trên bài đăng Shopee Video |
| 395 | `get_video_post_products` | `POST` | `sv.* /api/v2/video/get_video_post_products` | Shopee API - Danh sách sản phẩm gắn trong bài đăng Shopee Video |
| 396 | `get_video_posts_batch` | `POST` | `sv.* /api/v2/video/get_video_posts_batch` | Shopee API - Lấy thông tin & thống kê lượt xem hàng loạt Shopee Video |
| 397 | `get_webview_manifest` | `GET` | `live.* /api/v1/get_webview_manifest` | Shopee API - Danh sách tài nguyên tải trước cho trình duyệt WebView |
| 398 | `join_live_session` | `GET` | `live.* /api/v1/join_live_session` | Shopee API - join live session |
| 399 | `like_shopee_live` | `GET` | `live.* /api/v1/like_shopee_live` | Shopee API - like shopee live |
| 400 | `like_shopee_video` | `POST` | `sv.* /api/v2/video/like_shopee_video` | Shopee API - Thả tim (Like) hoặc Bỏ thích bài đăng Shopee Video |
| 401 | `pin_live_comment` | `GET` | `live.* /api/v1/pin_live_comment` | Shopee API - Ghim live comment |
| 402 | `poll_live_chatroom` | `GET` | `live.* /api/v1/poll_live_chatroom` | Shopee API - poll live chatroom |
| 403 | `report_short_drama_view` | `POST` | `live.* /api/v1/report_short_drama_view` | Shopee API - Báo cáo lượt xem & tiến độ xem tập phim ngắn Shopee Short Drama |
| 404 | `resolve_live_session_id` | `GET` | `live.* /api/v1/resolve_live_session_id` | Shopee API - resolve live session id |
| 405 | `share_shopee_video` | `POST` | `sv.* /api/v2/video/share_shopee_video` | Shopee API - Ghi nhận lượt chia sẻ (Share) bài đăng Shopee Video |
| 406 | `tab_reddot_status` | `POST` | `live.* /api/v1/tab_reddot_status` | Shopee API - Trạng thái chấm đỏ thông báo trên các tab nội dung |
| 407 | `view_shopee_video` | `POST` | `sv.* /api/v2/video/view_shopee_video` | Shopee API - Xem chi tiết Shopee Video, lấy link MP4 không logo & Báo cáo lượt xem (View) |
| 408 | `watch_shopee_live` | `GET` | `live.* /api/v1/watch_shopee_live` | Shopee API - watch shopee live |
## Thử đồ ảo AI (AIGC Try-On)

| # | Slug (`MinSign_Invoke`) | Method | Shopee Path | Description |
| :--- | :--- | :--- | :--- | :--- |
| 409 | `get_tryon_item_images` | `POST` | `mall.* /api/v4/tryon/get_tryon_item_images` | Shopee API - Danh sách ảnh sản phẩm hỗ trợ thử đồ AI |
| 410 | `get_tryon_model` | `POST` | `mall.* /api/v4/tryon/get_tryon_model` | Shopee API - Chi tiết người mẫu ảo AI |
| 411 | `get_tryon_models` | `POST` | `mall.* /api/v4/tryon/get_tryon_models` | Shopee API - Danh sách người mẫu ảo thử đồ AI (Try-On Models) |
| 412 | `get_tryon_product_entities` | `POST` | `mall.* /api/v4/tryon/get_tryon_product_entities` | Shopee API - Danh sách thực thể sản phẩm thử đồ AI |
| 413 | `remove_tryon_product_entity` | `POST` | `mall.* /api/v4/tryon/remove_tryon_product_entity` | Shopee API - Xóa sản phẩm khỏi danh sách thử đồ AI |
