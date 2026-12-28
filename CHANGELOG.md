# Changelog

All notable changes to **ShopeeAPI — MinSign Native Universal SDK (`minsign_sdk.dll`)** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Semantic Versioning.

---

## [2.7.1] — 2026-12-28

### Added — Shopee Video AI-Generated Label (`is_creator_claim_aigc`) + iOS Signing in `MinSign_UploadShopeeVideo`
- **AI-Generated Content Disclosure (`is_creator_claim_aigc`):** Added `isCreatorClaimAigc` (also accepts `is_creator_claim_aigc` and `isAiLabeled`) to both `MinSign_UploadShopeeVideo` (`upload_shopee_video`) and `MinSign_PrecheckVideoUpload` (`precheck_video_upload`). Automatically applied to both `/api/v2/biz/post/precheck` and `/api/v2/biz/post/create` (normal & duet modes) alongside `products[]` affiliate tags, keeping the flow at **2 signs/post**.
- **iOS Signing Support for Video Upload (`"platform": "ios"`):** Added `"platform": "android" | "ios"` to `MinSign_UploadShopeeVideo`, `MinSign_PrecheckVideoUpload`, and `MinSign_BindAccountDevice`, routing through `/api/v1/sign-ios` with Safari iOS TLS fingerprint and automatic Web-Poison cookie stripping to reduce `HTTP 418` blocks.
- **Wrappers & Example:** Updated Python (`wrappers/python/minsign_sdk.py`) and TypeScript (`wrappers/nodejs/minsign_sdk.d.ts`) signatures, and added `examples/upload_shopee_video_ios_aigc_th.py`.
- Rebuilt `bin/minsign_sdk.dll` (`20,363,006` bytes) and `include/minsign_sdk.h` (`6,986` bytes).

---

## [2.7.0] — 2026-12-18

### Added — Full 413 Shopee Endpoint Registry (`MinSign_ListShopeeAPIs` & `MinSign_CallShopeeAPI`) + 8-Country Matrix
- **Complete 413-API Catalog (`pkg/minsign/shopee_catalog.go`):** Added all 413 Shopee endpoints across 18 categories (Signing, Cookies, Affiliate, Products, Search, Shop, Cart, Checkout, Buyer Orders, Seller, Video, Vouchers/Coins, Shopee Chat, Account/Login, Security/KYC, Notifications, Shopee Live, AIGC Try-On) with full 8-country domain routing (`VN`, `ID`, `TH`, `MY`, `PH`, `SG`, `TW`, `BR`) and `"platform": "android" | "ios" | "web"`.
- **New C-ABI Exports (`87` total):** `MinSign_ListShopeeAPIs()` and `MinSign_CallShopeeAPI(reqJson)`, plus automatic fallback in `MinSign_Invoke(slug, reqJson)` for all 413 slugs.
- **Full Documentation:** Added [`docs/SHOPEE_413_ENDPOINTS.md`](./docs/SHOPEE_413_ENDPOINTS.md) with all 413 endpoints and the 8-country domain matrix.
- Rebuilt `bin/minsign_sdk.dll` (`20,339,162` bytes) and `include/minsign_sdk.h` (`6,986` bytes).

---

## [2.6.0] — 2026-12-18

### Added — 20 New Shopee Commerce, Order, Social, Live & Video Wrappers (85 C-ABI Exports)
- **Cart & Checkout (`5` APIs):** `MinSign_AddToCart` (`add_to_cart`), `MinSign_UpdateCartItem` (`update_cart_item`), `MinSign_RemoveCartItems` (`remove_cart_items`), `MinSign_GetCheckoutQuick` (`get_checkout_quick`), `MinSign_GetCheckoutDetail` (`get_checkout_detail`).
- **Buyer Orders (`4` APIs):** `MinSign_GetOrderList` (`get_order_list`), `MinSign_GetOrderDetail` (`get_order_detail`), `MinSign_CancelOrder` (`cancel_order`), `MinSign_ConfirmOrderReceive` (`confirm_order_receive`).
- **Social & Engagement (`3` APIs):** `MinSign_FollowShop` (`follow_shop`), `MinSign_UnfollowShop` (`unfollow_shop`), `MinSign_LikeItem` (`like_item`).
- **Shopee Live Actions (`3` APIs):** `MinSign_CommentShopeeLive` (`comment_shopee_live`), `MinSign_LikeShopeeLive` (`like_shopee_live`), `MinSign_ExitLiveSession` (`exit_live_session`).
- **Shopee Video & Account (`5` APIs):** `MinSign_LikeShopeeVideo` (`like_shopee_video`), `MinSign_CommentShopeeVideo` (`comment_shopee_video`), `MinSign_CheckVideoDownloadable` (`check_video_downloadable`), `MinSign_GetAccountVouchers` (`get_account_vouchers`), `MinSign_GetBuyerAddressList` (`get_buyer_address_list`).
- All 20 functions support `"platform": "android" | "ios"`, sticky `devices_vault.json`, and `MinSign_Invoke`.
- Added Interactive Categorized API Explorer at `https://vip-sign.minmintool.site/api-docs`.
- Rebuilt `bin/minsign_sdk.dll` (`20,213,278` bytes) and `include/minsign_sdk.h` (`6,889` bytes).

---

## [2.5.0] — 2026-12-18

### Added — Shopee iOS Mach-O SAP v2 Signing (`MinSign_SignIos` & uTLS `HelloIOS_Auto`)
- **iOS Signing Engine Integration (`/api/v1/sign-ios` & `"platform": "ios"`)**:
  - Added C-ABI export `MinSign_SignIos(reqJson)` (`sign_ios` in `MinSign_Invoke`) and `"platform": "ios"` support across `SignRaw`, `ExecuteSignedRequest`, `GetLiveSessionDetail`, `BuffLiveView`, `BuffLiveBatch`, Python (`sign_ios`), and Node.js (`signIos`, `SignIosRequest`).
  - Added `utls.HelloIOS_Auto` TLS fingerprint (`"ios"` / `"safari"` / `"safari15_5"`) and automatic `iosHeaders` (`User-Agent: iOS app Shopee appver=38640 ... platform=native_ios os_ver=18.1`, `spp-network-sap-enable: 1`, `x-sap-ri`, `x-sap-sec`) when `platform: "ios"` is used.
  - Updated `live_viewer.go` to send iOS `client-info` (`os=1;os_version=18.1;client_version=38640;platform=2`), iOS `User-Agent`, and iOS `rcmd/collect` metadata when `platform: "ios"`.
  - Rebuilt `bin/minsign_sdk.dll` (`20,022,447` bytes) and updated `include/minsign_sdk.h`, `README.md`, `README.vi.md`, and `docs/API_REFERENCE.md`.

## [2.4.5] — 2026-12-13

### Sync Release — Shopee App `3.87.12` (`38712`) Alignment
- **Signer & Header Alignment (`3.83.38` → `3.87.12` / `38712`)**:
  - Updated `DefaultAppVersion`, `User-Agent` (`appver=38712`), `EnsureMobileCookieUA`, `client-info` (`client_version=38712`), `shopee_app_version=38712`, `video_engine`, `live_viewer`, `cloud_live_pool`, `image_search`, `product_shop`, `vault`, and `sztracker_pb` (`3.87.12` / `RNVer 7027004`) to stay synced with the upgraded `3.87.12` signing server.
  - Rebuilt `bin/win-x64/minsign_sdk.dll` (`10,689,536` bytes).

---

## [2.4.4] — 2026-12-12

### Patch Release — `get_video_detail` View Count Recovery via Author Timeline Fallback
- **`get_video_detail` (`MinSign_GetVideoDetail`)**:
  - When `/api/v2/timeline/single` returns `418` and falls back to `share-video` HTML (`__NEXT_DATA__`), Shopee's HTML only includes `likeCount` & `commentCount` without `views`/`playCount`. Added `resolveVideoDetailViaAuthorTimeline` fallback using `authorName` (`videoUserName`) → `GetShopOverview` → `/api/v2/timeline/me` to recover real `views`, `likes`, `comments`, `shares`, clean watermark-free `mp4Url`, and `attachedProducts` (`resolvedVia: "author_timeline_fallback"`).
  - Also populated `comments` and `shares` in `fetchShareVideoHTMLFallback` when available.

---

## [2.4.3] — 2026-12-11

### Patch Release — `get_shop_videos` View/Stats Extraction & Timeline Pagination Fix
- **`get_shop_videos` (`MinSign_GetShopVideos`) & `get_video_detail` (`MinSign_GetVideoDetail`)**:
  - Always populate `views`, `likes`, `comments`, and `shares` (defaulting to `0` instead of omitting keys) and extract counts across `meta.count_info`, `meta`, root `count_info`, `data`, and top-level post fields (`views`, `view_count`, `play_count`, etc.).
  - Fixed `/api/v2/timeline/me` pagination query parameter from `page_token` to `page_context`.
  - Added detection for Shopee Video auth/login blocks (`code: 97900001`, `400002`, `error: 90309999`) so missing-cookie hints surface cleanly instead of silently returning empty results.
  - Added `json.Number` and numeric `string` parsing support in `intFromMap`.

---

## [2.4.2] — 2026-12-10

### Reliability Release — Full Web-Cookie (`Web+ST`) → Android Mobile Conversion & Comet WebSocket Keepalive Fix
- **Unified Web-to-Android Cookie & Header Emulation (`PrepareAndroidMobileCookie` + `ResolveAndroidLiveUserAgent`)**: Both Mobile App cookies and Web Browser cookies containing valid `SPC_ST` (`Web+ST`) are now sanitized identically across `pre_join`, `join_from_source`, `joinv2`, `play_url_list`, `wss://live-ws.*/im/v1/comet`, `SZTracker reportPB`, and `UBT c-api-bit` — stripping all Web browser tracking/WAF tokens (`AC_CERT_D`, `SPC_SEC_SI`, `shopee_webUnique_ccd`, `_sapid`, `ds`, `ssr-tz`, `SPC_CDS*`, `SC_DFP`, `SPC_EC`, `_hj*`, `_ga*`, `_fbp`, `_gcl*`) and injecting `shopee_app_version=38338`, `SPC_RNBV=7023009`, `shopee_rn_bundle_version=7023009`, and `UA=Shopee%20Android%20Beeshop...`.
- **Comet WebSocket Long-Hold Fix**: Cleared handshake `SetDeadline` after `101 Switching Protocols` and applied per-frame write deadlines across `Pong (0x0A)`, `CONF_RSP (2003)`, `PUSH_RSP (2001)`, and `HB_REQ (1000)` to prevent silent write timeouts during multi-hour Live holds.

---

## [2.4.1] — 2026-12-10

### Patch Release — Strict 1 Cookie = 1 Viewer Enforcement (Removed Guest Padding in Live Buff)
- **`start_eco_live_buff` (`MinSign_StartEcoLiveBuff`)**: Removed `allowGuestFill` Guest padding (`uid=0` guests are never counted toward Shopee Live `member_cnt` / viewer count). `viewerCount` now defaults to the exact number of provided Cookies (`0` = all provided cookies) and strictly rejects `0` cookies or `viewerCount > cookies.length` so sign units are never wasted on non-counting Guest slots.
- Updated `wrappers/python/minsign_sdk.py` (`viewer_count: int = 0`, `allowGuestFill: False`), `examples/buff_view_shopee_live.py`, `docs/API_REFERENCE.md`, and rebuilt `bin/win-x64/minsign_sdk.dll` (`v2.4.1`).

---

## [2.4.0] — 2026-12-10

### Feature Release — 60 Production APIs: "API Tiết Kiệm" Cloud Shopee Live Viewer Pool (`7 Signs / Eye / Hour`) & Interactive Web SDK Docs

#### Added — Group 9: "API Tiết Kiệm" (`EcoLiveBuff` — Cloud Shopee Live Viewer Pool)
- **`start_eco_live_buff` (`MinSign_StartEcoLiveBuff`)**: Starts a server-managed Shopee Live WebSocket holding job (`POST /api/v1/live-buff/start`) through customer-supplied Cookies & Proxies (`per_account`, `group_n`, or `shared_pool`) at a flat rate of **7 signs / 1 eye / 60 minutes** (`ceil(7 * durationMinutes / 60)`). Because Shopee Live requires uninterrupted WebSocket sessions and strict binary protocol commands (`joinv2`, Aegis HMAC, `SWITCH_SESSION_REQ`, 5s Wire Protobuf `HB_REQ`, and `SZTracker reportPB`), **API Tiết Kiệm** is now the recommended way to run Shopee Live viewers. Supports optional `waitUntilDone: true` polling.
- **`get_eco_live_buff_status` (`MinSign_GetEcoLiveBuffStatus`)**: Queries realtime WebSocket telemetry (`activeWs`, `realUidWs`, `maxWsCcu`, `viewerCount`, `logs`) for a specific `jobId`, lists caller jobs, or fetches live pricing/capacity (`configOnly: true`) at **0 signs**.
- **`stop_eco_live_buff` (`MinSign_StopEcoLiveBuff`)**: Stops an active Cloud Live Buff job immediately (`0` signs).
- **`score_live_cookies` (`MinSign_ScoreLiveCookies`)**: Scores Shopee Mobile/Web cookies (`0–100` pts, detects missing `SPC_ST` that causes `uid=0` downgrade, auto-patches `SPC_U=-` from `userid`) and previews `1:1` / `N:1` proxy assignments (`0` signs).
- Upgraded SDK documentation to an interactive 3-column **Web Docs Portal** at `https://vip-sign.minmintool.site/docs/minsign-native-sdk` and updated all 7 language wrappers (`Python`, `Node.js/TS`, `C#`, `C++17`, `Go`, `PHP 8 FFI`, `Java JNA`) + `minsign_sdk.dll` (`v2.4.0`).

---

## [2.3.0] — 2026-12-09

### Minor Feature & Reliability Release — 56 Production APIs (`check_product_video_live` + Live WS 401 Fix)

#### Added — Unified Product Video & Livestream Checker (`check_product_video_live`)
- **`check_product_video_live` (`MinSign_CheckProductVideoAndLive`)**: Concurrently checks in a single call whether a Shopee product (`productUrl` / shortlink / `shopId` + `itemId`) has:
  1. **Creator Showcase Videos** (`GetProductCreatorVideos` → `affiliate.<domain>/api/v3/gql?q=getAffiliateVideoCase`).
  2. **Product Intro Video** (`GetProductDetail` → `videoUrl` / `hasProductVideo` from `video_info_list`).
  3. **Shop Ongoing Livestream & Live Bag Presence** (`POST mall.<domain>/api/v4/shop/get_ongoing_live_stream` + `get_shop_base_v2` `ongoing_live_info` fallback, plus `GetLiveBagItems` when an active `liveSessionId` or explicit `liveUrl`/`liveSessionId` is available to populate `itemInLiveBag` and `liveCheckScope: "shop_ongoing_live_and_bag"`).
- Added [`examples/check_product_video_live.py`](./examples/check_product_video_live.py) and updated all 7 language wrappers (`Python`, `Node.js/TS`, `C#`, `C++17`, `PHP 8 FFI`, `Go`, `Java JNA`), 5-language READMEs, `docs/API_REFERENCE.md`, and `DOCS_MINSIGN_NATIVE_SDK.md`.

#### Fixed — Shopee Live Viewer (`BuffLiveView` / `BuffLiveBatch`) WebSocket 401 & Ended Stream Guard
- **WebSocket `ws upgrade HTTP 401` Guest Fallback (`live_viewer.go`)**: When a cookie contains `SPC_U` whose `SPC_ST` is expired or web-scoped, `joinv2` may still return `HTTP 200` with a guest `usersig` (`uid=0`), causing `wss://live-ws.<domain>/im/v1/comet` to reject the handshake with `HTTP 401`. `BuffLiveView` now automatically retries the WebSocket upgrade as Guest (`uid=0`) and falls back to a fresh guest `joinv2` if needed (`wsAuthFallback`), holding the full watch duration cleanly.
- **Ended Session Guard (`is_terminate=true`)**: `BuffLiveView` now exits immediately with `success: false` when `joinv2` reports `is_terminate: true`, and sets `success: false` if `simulateWait: true` with `connectWs: true` fails to establish the WebSocket session.
- Rebuilt `bin/win-x64/minsign_sdk.dll` (`v2.3.0`, 56 Action APIs / 60 C-ABI exports), `bin/win-x64/minsign_sdk.h`, `include/minsign_sdk.h`, and `minsign-buff-engine`.

---

## [2.2.1] — 2026-12-06

### Hotfix — Shopee Live `joinv2` HTTP 500 & WebSocket Comet Aegis Auth

#### Fixed
- **`get_live_session_detail` / `buff_live_view` / `buff_live_batch` (`live_viewer.go`)**:
  - Removed empty-string `"from_source_info": ""` and `"location": ""` fields from the `POST /api/v1/session/{id}/joinv2` JSON payload (Shopee's backend rejects empty-string values for those object fields with `HTTP 500` empty body).
  - Signed the `wss://live-ws.<domain>/im/v1/comet` HTTP/1.1 WebSocket Upgrade handshake with `X-Livestreaming-Auth` + `time-type` + `X-Livestreaming-Source: shopee` via shared `signLiveAegisAuth(...)` helper, fixing `ws upgrade HTTP 403 (err_code: 7913016 ErrorSVFailed)` so binary Protobuf `HB_REQ (1000)` / `CONF_RSP (2003)` sessions connect with `HTTP 101 Switching Protocols`.
  - Pre-mints `GetRiskToken` before `joinv2` if the device profile has no cached `SzRiskToken` yet so both `X-LS-SZ-TOKEN` and `af-ac-enc-sz-token` are attached on the very first `joinv2` call, and aligned fallback Android `User-Agent` strings to `appver=38338 platform=native_android`.

#### Changed
- Rebuilt `bin/win-x64/minsign_sdk.dll` (`v2.2.1`), `bin/win-x64/minsign_sdk.h`, and `include/minsign_sdk.h`.

---

## [2.2.0] — 2026-12-01

### Minor Feature Release — 55 Production APIs (Product Creator Video Showcase)

#### Added — Product Creator Video Showcase (`affiliate.shopee.*` + `sv.shopee.*`)
- **`get_product_creator_videos` (`MinSign_GetProductCreatorVideos`)**: Lists **"Video từ Nhà Sáng Tạo"** (creator showcase videos) attached to a Shopee product (`productUrl` including `s.shopee.*` shortlinks, `/opaanlp/{shop}/{item}`, `/product/{shop}/{item}`, or explicit `shopId` + `itemId`).
  - Automatically resolves shortlinks in 1 hop (`okhttp` UA to bypass JS redirect pages on `s.shopee.*`).
  - Executes `GetAffiliateVideoCaseQuery` (`affiliate.shopee.<domain>/api/v3/gql?q=getAffiliateVideoCase`) with normalized `viewCount`, `likeCount`, `caption`, `coverUrl`, `shareUrl`, and direct CDN `mp4Url` extracted from `landingData`.
  - Supports `enrichCreators: true` to concurrently fetch `__NEXT_DATA__` from `sv.shopee.<domain>/share-video/{encodedPostId}` and populate `creator.name` (`@username`), `creator.avatarUrl`, `commentCount`, and fallback `mp4Url`.
  - Supports `includeRelated: true` (`GetNeedReplaceItemRelatedVideoContentQuery`) with GraphQL `Long` string pagination (`limit`, `offset`) and detects expired sessions (`30001`/`30002` `"no login"` / `"cookie incorrect"`).

#### Changed
- Updated all 7 official language wrappers (`Python`, `Node.js/TS`, `C#`, `C++17`, `PHP 8 FFI`, `Go`, `Java JNA`), 5-language READMEs, `docs/API_REFERENCE.md`, and `DOCS_MINSIGN_NATIVE_SDK.md`.
- Rebuilt `minsign_sdk.dll` (`v2.2.0`, 55 Action APIs / 59 C-ABI exports), `minsign_sdk.h`, and `minsign-buff-engine`.

---

## [2.1.0] — 2026-11-27

### Minor Feature Release — 54 Production APIs (+10 MCN, Invitation Accept `acp` & Affiliate Center APIs)

#### Added — Shopee MCN Partnership & Invitation Accept (`affiliate.shopee.*` + `mcn.affiliate.shopee.*`)
- **`get_affiliate_user_profile` (`MinSign_GetAffiliateUserProfile`)**: Queries `GET https://affiliate.<domain>/api/v3/user/profile` (Web Chrome 131 + Mobile fallback) returning `affiliateId`, `region`, `paymentSettingStatus`, `paymentSettingTaxStatus`, and `isAllowMcnSetAds`.
- **`get_mcn_partnership_status` (`MinSign_GetMcnPartnershipStatus`)**: Scans `mcnOngoingPartnershipDetailAndPendingRequest` + `mcnPendingPartnershipInvitationList` (plus optional `mcnEntryPointInfoQuery` / `checkAffiliateHasOngoingPartnership`), with automatic REST fallback via `user/profile` + `report/list`.
- **`reply_mcn_invitation` (`MinSign_ReplyMcnInvitation`)**: Accepts or rejects MCN invitations (`mcnKOLReplyToMCNRequest`) with auto-resolution of `mcnId` / `requestId` and post-reply verification (also accessible via `acp_mcn_invitation` / `accept_mcn_invitation` in `MinSign_Invoke`).
- **`get_mcn_kol_partnerships` (`MinSign_GetMcnKolPartnerships`)**: Lists KOL/Affiliate partnerships on the MCN Portal (`getMCNAndKOLPartnershipListQuery`) with status/filter support and optional MCN config/permissions metadata.
- **`send_mcn_partnership_invitation` (`MinSign_SendMcnPartnershipInvitation`)**: Resolves username/affiliateId (`checkUsernameWhenMCNSendPartnershipInvitation` / `checkAffiliateIdWhenMCNSendPartnershipInvitation`) and sends invitations via `MCNSendPartnershipInvitationMutation`.
- **`manage_mcn_partnership` (`MinSign_ManageMcnPartnership`)**: Executes MCN-side partnership actions (`MCNReplyToKOLRequest`, `MCNRequestChangeFeeRate`, `MCNRequestPartnershipExtension`, `MCNCancelPartnership`, `getPartnershipRequestHistoryGroupByContractId`).
- **`get_mcn_analytics` (`MinSign_GetMcnAnalytics`)**: Queries MCN core metrics (`queryMCNPerformanceCoreMetrics`), affiliate analytics (`queryMCNAffiliateAnalytics`), campaigns (`campaigns`, `MCNCampaignDetail`), and `getBasicInfo`.

#### Added — Affiliate Creator Center (Payment, Tax, Clicks & Billing)
- **`get_affiliate_payment_tax` (`MinSign_GetAffiliatePaymentTax`)**: Queries `GET /api/v3/payment_setting/display` with normalized bank, TIN/CCCD, and EWT/VAT tax statuses.
- **`get_affiliate_click_report` (`MinSign_GetAffiliateClickReport`)**: Queries `GET /api/v1/click_report/list` for click telemetry by time range.
- **`get_affiliate_billing` (`MinSign_GetAffiliateBilling`)**: Queries `GET /api/v3/payment/billing_list` + `billing_detail` returning normalized gross amount, withheld tax, MCN management deductions, and net payouts.

#### Changed
- Updated `CountryConfig` (`countries.go`) with `McnAffiliateDomain` (`mcn.affiliate.shopee.*`) across all 8 regions and added `mcn.affiliate.` Origin/Referer handling in `ExecuteSignedRequest`.
- Updated all 7 language wrappers (`Python`, `Node.js/TS`, `C#`, `C++17`, `PHP 8 FFI`, `Go`, `Java JNA`), rebuilt `minsign_sdk.dll` + `minsign_sdk.h` + `minsign-buff-engine.exe`, and bumped `MinSign_Version()` to `"2.1.0"`.

---

## [2.0.0] — 2026-11-25

### Major Release — 44 Production APIs, 7 Language Wrappers & Dual App + Web Security Signing

#### Added — Dual Signing Engine (Web Chrome 131 Signer)
- **`sign_web` (`MinSign_SignWeb`)**: Dedicated Chrome 131 Web Signer calling `/api/v1/web/sign` on MinSign Cloud, returning Chrome 131 Web security headers and `patchedCookie` for Shopee Web & Affiliate portals.
- **`clientType` selector (`"app"` | `"web"`)**: Added `clientType` support to both `sign_raw` (`MinSign_SignRaw`) and `execute_signed_request` (`MinSign_ExecuteSignedRequest`) so developers can switch seamlessly between Android App UniDBG signing and Chrome 131 Web signing.

#### Added — Commerce, Discovery & Batch Intelligence (6 New APIs)
- **`resolve_shopee_url` (`MinSign_ResolveShopeeUrl`)**: Universal Shopee URL parser & builder supporting product URLs (`/product/{shop}/{item}`, `-i.{shop}.{item}`), shop URLs, Shopee Video (`share-video`, `post_id`), Shopee Live (`session`), shortlink redirection (`shp.ee`, `s.shopee.*` with `followRedirect: true`), and canonical URL generation across all 8 regions.
- **`batch_get_product_details` (`MinSign_BatchGetProductDetails`)**: Bounded Go goroutine worker pool (default concurrency `5`, max `16`) rotating `proxies[]` and `cookies[]` to fetch multiple products concurrently while preserving input order.
- **`get_product_ratings` (`MinSign_GetProductRatings`)**: Signed buyer rating & review scraper (`api/v2/item/get_ratings`) with auto URL parsing, pagination, star filters, star summary counts, and attached image/video URLs.
- **`get_flash_sale_items` (`MinSign_GetFlashSaleItems`)**: Auto-discovers active Flash Sale sessions (`get_all_sessions`) and fetches discounted flash-sale items (`flash_sale_batch_get_items` / `get_all_itemids`).
- **`get_recommend_products` (`MinSign_GetRecommendProducts`)**: Queries `api/v4/recommend/recommend` for `item_detail_similar_items` (when `itemId` is supplied) or `daily_discover_main` feeds.
- **`get_search_suggestions` (`MinSign_GetSearchSuggestions`)**: Queries `api/v4/search/search_suggestion` / `search_hint` for real-time keyword autocomplete suggestions.

#### Added — Account, Cart, Affiliate Analytics & Live Commerce (6 New APIs)
- **`get_account_profile` (`MinSign_GetAccountProfile`)**: Cookie health check & account identity endpoint (`api/v4/account/basic/get_account_info`) returning `alive`, `userId`, `shopId`, `username`, `emailVerified`, `phoneVerified`, `isSeller`, and `portrait`.
- **`get_cart_summary` (`MinSign_GetCartSummary`)**: Retrieves normalized shopping cart shop groups, total item count, and subtotal via `api/v4/cart/get` (with automatic `api/v4/cart/mini` fallback).
- **`claim_shop_voucher` (`MinSign_ClaimShopVoucher`)**: Claims/saves shop vouchers via `POST api/v2/voucher_wallet/save_voucher` with Layer-2 Risk Headers (`attachRiskHeaders: true`) enabled automatically.
- **`get_affiliate_offer_list` (`MinSign_GetAffiliateOfferList`)**: Uses `sign_web` + `Affiliate-Program-Type: 1` against `https://affiliate.<domain>/api/v3/offer/product/list` to discover high-commission products (`commissionRate`, `sellerCommissionRate`, monthly `sales`, `price`, `imageUrl`, `productLink`).
- **`get_affiliate_commission_report` (`MinSign_GetAffiliateCommissionReport`)**: Uses `sign_web` against `https://affiliate.<domain>/api/v3/report/list` to query conversion & commission payout records by Unix timestamp range.
- **`get_live_bag_items` (`MinSign_GetLiveBagItems`)**: Resolves Live URL / `sessionId` and queries `https://live.<domain>/api/v1/session/{sessionId}/more_items` to extract pinned Live shopping bag products, discounts, stock, and affiliate metadata.

#### Added — 3 New Official Language Wrappers & TypeScript Definitions (7 Languages Total)
- **PHP 8.1+ FFI Wrapper**: [`wrappers/php/MinSignSdk.php`](./wrappers/php/MinSignSdk.php) + [`examples/quickstart_php.php`](./examples/quickstart_php.php)
- **Go Zero-CGO Wrapper**: [`wrappers/go/minsign.go`](./wrappers/go/minsign.go) (`syscall.NewLazyDLL`) + [`examples/quickstart_go.go`](./examples/quickstart_go.go)
- **Java JNA Wrapper**: [`wrappers/java/MinSignSdk.java`](./wrappers/java/MinSignSdk.java) + [`examples/QuickstartJava.java`](./examples/QuickstartJava.java)
- **TypeScript Definitions**: [`wrappers/nodejs/minsign_sdk.d.ts`](./wrappers/nodejs/minsign_sdk.d.ts) covering all 44 APIs.

#### Added — Examples & Global Documentation
- Added [`examples/batch_product_scraper.py`](./examples/batch_product_scraper.py), [`examples/affiliate_hunter.py`](./examples/affiliate_hunter.py), and [`examples/live_bag_scraper.py`](./examples/live_bag_scraper.py).
- Added [`docs/API_REFERENCE.md`](./docs/API_REFERENCE.md), [`docs/QUICKSTART_BY_LANGUAGE.md`](./docs/QUICKSTART_BY_LANGUAGE.md), and [`docs/USE_CASES_AND_PLAYBOOKS.md`](./docs/USE_CASES_AND_PLAYBOOKS.md).
- Upgraded multilingual READMEs (`README.md`, `README.vi.md`, `README.id.md`, `README.th.md`, `README.zh.md`) to v2.0.0.

#### Changed
- Updated all 4 existing wrappers (`Python`, `Node.js`, `C#`, `C++17`) to expose all 44 Action APIs (48 total C-ABI exports) and `clientType` support.
- Bumped `MinSign_Version()` to `"2.0.0"`.

---

## [1.5.0] — 2026-11-23

### Added — Shopee Affiliate Link Converter & Batch Shortener (31 Action APIs)
- **`convert_affiliate_link` (`MinSign_ConvertAffiliateLink`)**: Converts standard Shopee product URLs, competitor `aff_id` URLs, `universal-link`s, or `s.shopee.*` / `shp.ee` shortlinks into official tracked Affiliate short links via `affiliate.shopee.*/api/v3/gql?q=batchCustomLink`, supporting `subId1..subId5`, automatic region detection, and automatic MinSign + RiskToken retry on `90309999`.
- **`batch_convert_affiliate_links` (`MinSign_BatchConvertAffiliateLinks`)**: Batch converts multiple URLs in auto-chunked GraphQL calls (20–50 links per request) with per-item tracking `subIds`.

---

## [1.4.0] — 2026-11-20

### Added — Multi-Threaded Shopee Live View & WebSocket Heartbeat Engine (29 Action APIs)
- **`get_live_session_detail` (`MinSign_GetLiveSessionDetail`)**: Resolves Live URLs (`live.shopee.*`, `shp.ee`) or `sessionId`, signs Aegis (`X-Livestreaming-Auth`) + MinSign for `joinv2` & `play_url_list`, returning `roomId`, `viewerCount`, `memberCnt`, `usersig`, and CDN `playUrls`.
- **`buff_live_view` (`MinSign_BuffLiveView`)**: Executes a full single-viewer Live session (`joinv2` → FLV/HLS stream pull → RFC 6455 WebSocket `wss://live-ws.<dom>/im/v1/comet` Wire Protobuf `HB_REQ` → `SZTracker` `reportPB` `10002`/`10003`/`10007` → optional `/like` → clean `/exit`).
- **`buff_live_batch` (`MinSign_BuffLiveBatch`)**: Multi-threaded Go worker pool rotating `proxies[]` and `cookies[]` with configurable `staggerMs` and stream-lite options.
- Added [`examples/buff_view_shopee_live.py`](./examples/buff_view_shopee_live.py).

---

## [1.3.0] — 2026-11-06

### Added — Pure-HTTP Visual Product Search & AI Bounding Box (26 Action APIs)
- **`search_products_by_image` (`MinSign_SearchProductsByImage`)**: Visual search supporting 5 image input modes (local file path, Base64 clipboard, external TikTok/1688/Taobao URL, Shopee CDN image hash, or Shopee product URL) with `SimilarProducts` and `CheaperOptions` result types.
- **`get_image_bounding_box` (`MinSign_GetImageBoundingBox`)**: Zero-cookie, zero-credit AI object detection returning `left,top,width,height` bounding boxes for multi-object photos.
- Added [`examples/image_search_shopee.py`](./examples/image_search_shopee.py) and [`DOCS_TIM_SAN_PHAM_BANG_ANH.md`](./DOCS_TIM_SAN_PHAM_BANG_ANH.md).

---

## [1.2.0] — 2026-11-01

### Added — Layer-2 Android Device Risk Token Engine (24 Action APIs)
- **`get_risk_token` (`MinSign_GetRiskToken`)**: Mints and caches full Layer-2 Android Device Risk Tokens (`af-ac-enc-sz-token`, `riskToken`, `dfp`, `longToken`, `shpSecData`, `miniToken`) bound 1:1 to each account's persistent hardware profile in `devices_vault.json`.
- Added `attachRiskHeaders`, `includeRiskTokens`, and `forceRefreshRisk` flags to `sign_raw` and `execute_signed_request` for sensitive checkout, cart, and voucher endpoints.

---

## [1.1.0] — 2026-10-31

### Added — Real-Time Affiliate Shop Monitoring & Watermark-Free Video Scraper (23 Action APIs)
- **`get_shop_newest_products` (`MinSign_GetShopNewestProducts`)**: Real-time newest product monitor (`rcmd_items?sort_type=2` + Affiliate offer enrichment + Zero-Cookie fallback) with `sinceItemId`, `sinceTimestamp`, and `withinHours` filters.
- **`get_shop_videos` (`MinSign_GetShopVideos`)**: Resolves `shopUrl`/`shopId`/`username` to Shopee Video channel `userId`, paginates across `maxPages`, and returns watermark-free CDN `mp4Url` + `attachedProducts[]`.

---

## [1.0.0] — 2026-10-29

### Initial Public Release (21 Action APIs, 4 Language Wrappers, 8 Shopee Regions)
- Native Windows x64 C-ABI DLL (`minsign_sdk.dll`) powered by Go `uTLS` (Android OkHttp4) and MinSign Cloud Signer (`https://vip-sign.minmintool.site`).
- Local persistent sticky Android 14 device vault (`devices_vault.json`) with optional `AES-256-GCM` encryption.
- Core Commerce & Shop APIs (`get_product_detail`, `get_shop_overview`, `get_shop_products`, `get_shop_categories`, `get_shop_vouchers`, `search_products`, `get_category_tree`) across `VN`, `ID`, `TH`, `MY`, `PH`, `SG`, `TW`, `BR`.
- Pure-API 4-step Shopee Video uploader (`upload_shopee_video`, `precheck_video_upload`, `get_affiliate_products`), `<10ms` `.mp4` binary fingerprint mutator (`mutate_mp4_fingerprint`), and multi-threaded video view booster (`buff_video_view`, `buff_video_batch`, `get_video_detail`, `get_channel_and_hashtag_videos`).
- Universal signed gateway (`execute_signed_request`) and system/vault APIs (`check_api_key`, `bind_account_device`, `list_local_devices`, `remove_local_device`, `sign_raw`).
- Initial wrappers for **Python**, **Node.js**, **C#**, and **C++17**.
