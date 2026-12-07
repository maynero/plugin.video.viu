import time
import xbmcaddon

ADDON = xbmcaddon.Addon()
ADDON_ID = ADDON.getAddonInfo("id")
VIU_TOKEN_URL = f"https://api-gateway-global.viu.com/api/auth/token?v={int(time.time())}"
VIU_COLLECTION_URL = "https://api-gateway-global.viu.com/api/mobile?platform_flag_label=web&area_id={area_id}&language_flag_id={language_flag_id}&ut=1&platformFlagLabel=web&areaId={area_id}&languageFlagId={language_flag_id}&countryCode={region}&r=%2Fcategory%2Fseries&length={length}&offset={offset}&category_id={category_id}"
VIU_PRODUCTS_URL = "https://api-gateway-global.viu.com/api/mobile?platform_flag_label=web&area_id={area_id}&language_flag_id={language_flag_id}&ut=1&platformFlagLabel=web&areaId={area_id}&languageFlagId={language_flag_id}&countryCode={region}&r=%2Fvod%2Fproduct-list&os_flag_id=1&series_id={product_id}&size=-1&sort=desc"
VIU_PRODUCT_URL = "https://api-gateway-global.viu.com/api/mobile?platform_flag_label=web&area_id={area_id}&language_flag_id={language_flag_id}&ut=1&platformFlagLabel=web&areaId={area_id}&languageFlagId={language_flag_id}&countryCode={region}&r=%2Fvod%2Fdetail&product_id={product_id}&os_flag_id=1"
VIU_SEARCH_URL = "https://api-gateway-global.viu.com/api/mobile?platform_flag_label=web&area_id={area_id}&language_flag_id={language_flag_id}&ut=1&platformFlagLabel=web&areaId=5&languageFlagId={language_flag_id}&countryCode={region}&r=%2Fsearch%2Fvideo&keyword={query}&page=1&limit=100"
VIU_STREAM_URL = "https://api-gateway-global.viu.com/api/playback/distribute?cpreference_id=&language_flag_id={}&ccs_product_id={}"
VIU_SETTING_URL = "https://api-gateway-global.viu.com/api/mobile?r=/setting/query2&platform_flag_label=web"
VIU_SEARCH_API_URL = "https://api-gateway-global.viu.com/api/mobile?r=/search/video&language_flag_id={}&cpreference_id=&platform_flag_label=web"
VIU_RECOMMENDATION_URL = "https://www.viu.com/ott/ph/index.php?r=home/ajax-index&area_id={}&language_flag_id={}"
VIU_USER_STATUS_URL = f"https://api-gateway-global.viu.com/api/subscription/status?v={int(time.time())}"
VIU_LOGIN_URL = "https://api-gateway-global.viu.com/api/auth/login"
