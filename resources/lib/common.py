import time
import xbmcaddon

ADDON = xbmcaddon.Addon()
ADDON_ID = ADDON.getAddonInfo("id")
VIU_TOKEN_URL = f"https://api-gateway-global.viu.com/api/auth/token?v={int(time.time())}"
VIU_VALIDATE_URL = "https://api-gateway-global.viu.com/api/account/v2/validate"
VIU_LOGIN_URL = "https://api-gateway-global.viu.com/api/auth/login?platform_flag_label=web&ut=1&platformFlagLabel=web"
VIU_ITEMS_API_URL = "https://api-gateway-global.viu.com/api/mobile?platform_flag_label=web&ut=1&platformFlagLabel=web"
VIU_COLLECTION_URL = f"{VIU_ITEMS_API_URL}&r=%2Fcategory%2Fseries"
VIU_PRODUCTS_URL = f"{VIU_ITEMS_API_URL}&r=%2Fvod%2Fproduct-list&os_flag_id=1&size=-1&sort=desc"
VIU_PRODUCT_URL = f"{VIU_ITEMS_API_URL}&r=%2Fvod%2Fdetail&os_flag_id=1"
VIU_SEARCH_URL = f"{VIU_ITEMS_API_URL}&r=%2Fsearch%2Fvideo&page=1&limit=49"
VIU_STREAM_URL = "https://api-gateway-global.viu.com/api/playback/distribute?cpreference_id=&language_flag_id={}&ccs_product_id={}"
VIU_SETTING_URL = "https://api-gateway-global.viu.com/api/mobile?r=/setting/query2&platform_flag_label=web"
VIU_RECOMMENDATION_URL = "https://www.viu.com/ott/ph/index.php?r=home/ajax-index&area_id={}&language_flag_id={}"
VIU_USER_STATUS_URL = f"https://api-gateway-global.viu.com/api/subscription/status?v={int(time.time())}"
