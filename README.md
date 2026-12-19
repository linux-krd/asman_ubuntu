<div align="center">

<img src="packaging/icons/asman-256.png" width="120" alt="Asman">

# Asman · آسمان · ئاسمان

**A clean weather app for Debian / Ubuntu with a top-bar indicator**

[English](#english) · [فارسی](#فارسی) · [کوردی](#کوردی)

</div>

<p align="center">
  <img src="https://github.com/linux-krd/asman_ubuntu/blob/main/docs/screenshots/Screenshot%20From%202026-12-19%2022-09-21.png" width="78%">
</p>

> Screenshots use sample data.

---

## کوردی

**ئاسمان** ئەپێکی کەشناسییە بۆ دێبیان/ئوبونتو. دۆخی کەشی هەر شارێکی جیهان، پێشبینی ١٠ ڕۆژ و وردەکارییەکان (هەستپێکراو، بارین، دیتن، شێ، پەستان، با، مانگ، هەڵهاتن و ئاوابوون، UV) پیشان دەدات و **ناوی شار، پلەی گەرمی و ئایکۆنی دۆخی کەش لە بارەکەی سەرەوە** دادەنێت.

**تایبەتمەندییەکان:** زیادکردنی هەر شارێک · دیزاینی کارت لەگەڵ وێنەی دۆخی کەش · بەراوردکردنی سەرچاوەکان (Open-Meteo، WeatherAPI، OpenWeatherMap) · ڕووناک/تاریک بە شێوەی خۆکار · کوردی، فارسی، ئینگلیزی لەگەڵ ڕاستەوچەپ و ژمارەی خۆماڵی · °C/°F · یەک نموونە.

**دامەزراندن:**
```bash
sudo apt install ./asman_<version>_all.deb
asman
```

**کلیلی API:** لە *ڕێکخستنەکان ← کلیلی API*. Open-Meteo بێ کلیل کار دەکات.

دروستکراوی **کورد لینوکس** · [www.linux.krd](https://www.linux.krd) · مۆڵەتی GPL-3.0


## English

Asman is a weather desktop app for Debian/Ubuntu. It shows the current conditions for any city in the world, a 10-day forecast, detail tiles (feels like, precipitation, visibility, humidity, pressure, wind, moon phase, sunrise/sunset, UV) and puts the **city name, temperature and a condition icon in the top bar**.

### Features
- Add any city in the world (search in settings), pin one to the top bar
- Card design with condition artwork (sunny, haze, rain, snow, storm, clear night…)
- 10-day forecast with temperature-range bars
- Detail tiles: feels like, averages, precipitation, visibility, humidity, pressure gauge, wind compass, moon, sunrise/sunset, UV
- **Compare sources**: Open-Meteo, WeatherAPI and OpenWeatherMap side by side
- Light / dark theme following the system
- Languages: Kurdish (Sorani), Persian, English — with RTL layout and local digits (۰۱۲ / ٠١٢ / 012)
- °C / °F, km / mi
- Single instance: launching it again just shows the existing window

### Install
Download the latest `.deb` from **Releases**, then:

```bash
sudo apt install ./asman_<version>_all.deb
asman
```

Requirements (installed automatically): `python3-gi`, GTK 3, WebKit2GTK (4.1 or 4.0), AppIndicator (Ayatana).

> **GNOME note:** the top-bar indicator needs the *AppIndicator and KStatusNotifierItem Support* extension (included by default on Ubuntu).

### Data sources & API keys
| Source | Key | Notes |
|---|---|---|
| [Open-Meteo](https://open-meteo.com/) | not needed | default; CC BY 4.0. A key is only for the commercial plan |
| [WeatherAPI](https://www.weatherapi.com/) | free key | free plan gives 3 forecast days |
| [OpenWeatherMap](https://openweathermap.org/api) | key | uses One Call 3.0 (separate subscription, free daily quota) |

Add keys in **Settings → API keys**. If the chosen source fails, the app falls back to Open-Meteo.

Settings are stored in `~/.config/weather-krd/state.json` (plain text, keys are **not** encrypted).

### Build from source
```bash
./build-deb.sh          # → dist/asman_<version>_all.deb
# or run directly:
python3 src/main.py
```

### Project layout
```
src/            app (main.py = GTK + tray, www/ = UI)
packaging/      Debian control, .desktop, icons
build-deb.sh    package builder
```

### Credits
Made by **Kurd Linux** · [www.linux.krd](https://www.linux.krd) · GPL-3.0.
Font: [Vazirmatn](https://github.com/rastikerdar/vazirmatn) (OFL). Weather data: Open-Meteo.com (CC BY 4.0), WeatherAPI.com, OpenWeatherMap.

---

## فارسی

**آسمان** یک اپ هواشناسی برای دبیان/اوبونتو است. وضعیت هوای هر شهر دنیا، پیش‌بینی ۱۰ روزه و کاشی‌های جزئیات (دمای حس‌شده، بارش، دید، رطوبت، فشار، باد، ماه، طلوع و غروب، UV) را نشان می‌دهد و **نام شهر، دما و آیکون وضعیت هوا را در نوار بالا** می‌گذارد.

**امکانات:** افزودن هر شهر · طراحی کارتی با تصویر وضعیت هوا · مقایسهٔ منابع (Open-Meteo، WeatherAPI، OpenWeatherMap) · حالت روز و شب خودکار · کوردی، فارسی، انگلیسی با چیدمان راست‌به‌چپ و ارقام محلی · °C/°F · اجرای تک‌نمونه‌ای.

**نصب:**
```bash
sudo apt install ./asman_<version>_all.deb
asman
```
نشانگر نوار بالا در GNOME افزونهٔ *AppIndicator and KStatusNotifierItem Support* می‌خواهد.

**کلید API:** از *تنظیمات ← کلید API*. Open-Meteo بدون کلید کار می‌کند.

ساخته‌شده توسط **کورد لینوکس** · [www.linux.krd](https://www.linux.krd) · مجوز GPL-3.0

---

