"""
Configuration file for IBO-S VPN project

This file can be customized to change default settings.
"""

# VPN Server Configuration
DEFAULT_VPN_SERVER = "vpn.example.com"
DEFAULT_VPN_PORT = 1194

# Application Settings
APP_NAME = "IBO-S VPN"
APP_VERSION = "1.0.0"
APP_AUTHOR = "IBO-GIF"

# Supported Platforms
WINDOWS_MIN_VERSION = "7"  # Windows 7 or later
ANDROID_MIN_VERSION = "5.0"  # Android 5.0 or later (API 21)

# UI Settings
DARK_MODE = True
THEME_COLOR = "#2196F3"

# Performance
MTU_SIZE = 1500
CONNECTION_TIMEOUT = 30
BUFFER_SIZE = 4096

# Security
HASH_ALGORITHM = "sha256"
ENABLE_LOGGING = True
LOG_LEVEL = "INFO"

# Build Settings
WINDOWS_EXE_SIZE_WARNING = 100  # MB
ANDROID_APK_SIZE_WARNING = 50   # MB

# ============================================
# VPN SERVERS CONFIGURATION
# ============================================

# FREE SERVERS (доступны без подписки)
FREE_SERVERS = {
    "Russia": {
        "address": "vpn-ru.ibosvpn.com",
        "port": 1194,
        "country_code": "RU",
        "flag": "🇷🇺",
        "protocol": "TCP",
        "status": "active"
    },
    "USA": {
        "address": "vpn-us.ibosvpn.com",
        "port": 1194,
        "country_code": "US",
        "flag": "🇺🇸",
        "protocol": "TCP",
        "status": "active"
    },
    "Kazakhstan": {
        "address": "vpn-kz.ibosvpn.com",
        "port": 1194,
        "country_code": "KZ",
        "flag": "🇰🇿",
        "protocol": "TCP",
        "status": "active"
    },
    "Germany": {
        "address": "vpn-de.ibosvpn.com",
        "port": 1194,
        "country_code": "DE",
        "flag": "🇩🇪",
        "protocol": "TCP",
        "status": "active"
    },
    "China": {
        "address": "vpn-cn.ibosvpn.com",
        "port": 1194,
        "country_code": "CN",
        "flag": "🇨🇳",
        "protocol": "TCP",
        "status": "active"
    },
    "Japan": {
        "address": "vpn-jp.ibosvpn.com",
        "port": 1194,
        "country_code": "JP",
        "flag": "🇯🇵",
        "protocol": "TCP",
        "status": "active"
    }
}

# PREMIUM SERVERS (доступны с подпиской)
PREMIUM_SERVERS = {
    "United Kingdom": {
        "address": "vpn-uk.ibosvpn.com",
        "port": 1194,
        "country_code": "GB",
        "flag": "🇬🇧",
        "protocol": "TCP",
        "status": "active"
    },
    "France": {
        "address": "vpn-fr.ibosvpn.com",
        "port": 1194,
        "country_code": "FR",
        "flag": "🇫🇷",
        "protocol": "TCP",
        "status": "active"
    },
    "Canada": {
        "address": "vpn-ca.ibosvpn.com",
        "port": 1194,
        "country_code": "CA",
        "flag": "🇨🇦",
        "protocol": "TCP",
        "status": "active"
    },
    "Australia": {
        "address": "vpn-au.ibosvpn.com",
        "port": 1194,
        "country_code": "AU",
        "flag": "🇦🇺",
        "protocol": "TCP",
        "status": "active"
    },
    "Singapore": {
        "address": "vpn-sg.ibosvpn.com",
        "port": 1194,
        "country_code": "SG",
        "flag": "🇸🇬",
        "protocol": "TCP",
        "status": "active"
    },
    "India": {
        "address": "vpn-in.ibosvpn.com",
        "port": 1194,
        "country_code": "IN",
        "flag": "🇮🇳",
        "protocol": "TCP",
        "status": "active"
    },
    "Brazil": {
        "address": "vpn-br.ibosvpn.com",
        "port": 1194,
        "country_code": "BR",
        "flag": "🇧🇷",
        "protocol": "TCP",
        "status": "active"
    },
    "Mexico": {
        "address": "vpn-mx.ibosvpn.com",
        "port": 1194,
        "country_code": "MX",
        "flag": "🇲🇽",
        "protocol": "TCP",
        "status": "active"
    },
    "South Korea": {
        "address": "vpn-kr.ibosvpn.com",
        "port": 1194,
        "country_code": "KR",
        "flag": "🇰🇷",
        "protocol": "TCP",
        "status": "active"
    },
    "Thailand": {
        "address": "vpn-th.ibosvpn.com",
        "port": 1194,
        "country_code": "TH",
        "flag": "🇹🇭",
        "protocol": "TCP",
        "status": "active"
    }
}

# All servers combined
ALL_SERVERS = {**FREE_SERVERS, **PREMIUM_SERVERS}
