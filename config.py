# 봇 설정
BOT_PREFIX = "!"

# 소스 채널 ID (메시지를 입력하는 채널)
SOURCE_CHANNEL_ID = 1347240027452739637  # #korean

# 타겟 채널 매핑 { 채널ID: 언어코드 }
TARGET_CHANNELS = {
    1347255080230981745: "en",     # #english
    1347255109901619330: "fr",     # #french
    1347258383392309371: "sk",     # #slovak
    1356106395753382088: "zh-cn",  # #chinese
    1356106750473932951: "it",     # #italian
    1389077357838729227: "ja",     # #japanese
    1499437803245928519: "pt",     # #brazil
    1499613775589015734: "de",     # #german
}

# 언어 메타
LANG_META = {
    "en":    {"name": "English",     "flag": "🇺🇸"},
    "fr":    {"name": "Français",    "flag": "🇫🇷"},
    "sk":    {"name": "Slovenčina",  "flag": "🇸🇰"},
    "zh-cn": {"name": "中文(简体)",   "flag": "🇨🇳"},
    "it":    {"name": "Italiano",    "flag": "🇮🇹"},
    "ja":    {"name": "日本語",       "flag": "🇯🇵"},
    "pt":    {"name": "Português",   "flag": "🇧🇷"},
    "de":    {"name": "Deutsch",     "flag": "🇩🇪"},
    "ko":    {"name": "한국어",       "flag": "🇰🇷"},
}

def get_lang_meta(code: str) -> dict:
    return LANG_META.get(code, {"name": code, "flag": "🌐"})
