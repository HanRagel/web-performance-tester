import csv

from selenium import webdriver
from selenium.common.exceptions import WebDriverException

SITELER = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://github.com",
    "https://www.google.com",
    "https://stackoverflow.com",
]
OLCUM_SAYISI = 10
DENEME_HAKKI = 3
CSV_DOSYASI = "sonuclar.csv"


def yuklenme_suresi_olc(url):
    """Siteyi temiz bir tarayıcıda açar, yüklenme süresini ms olarak döndürür."""
    driver = webdriver.Chrome()
    try:
        driver.set_page_load_timeout(60)
        driver.get(url)
        timing = driver.execute_script("return window.performance.timing")
        return timing["domComplete"] - timing["navigationStart"]
    finally:
        driver.quit()


def siteyi_test_et(url):
    """Siteyi 10 kez ölçer, hata olursa o ölçümü tekrar dener."""
    sureler = []
    for i in range(1, OLCUM_SAYISI + 1):
        for deneme in range(1, DENEME_HAKKI + 1):
            try:
                sure = yuklenme_suresi_olc(url)
                sureler.append(sure)
                print(f"  Ölçüm {i}/{OLCUM_SAYISI}: {sure} ms")
                break
            except WebDriverException as hata:
                print(f"  Ölçüm {i}, deneme {deneme} başarısız: {type(hata).__name__}")
    return sureler


def csv_kaydet(sonuclar):
    """Her site için bir satır: 10 ölçüm + ortalama, en düşük, en yüksek."""
    basliklar = ["Site"]
    basliklar += [f"Ölçüm {i} (ms)" for i in range(1, OLCUM_SAYISI + 1)]
    basliklar += ["Ortalama (ms)", "En Düşük (ms)", "En Yüksek (ms)"]

    # utf-8-sig ve ; ayracı: Türkçe Excel'de düzgün açılması için
    with open(CSV_DOSYASI, "w", newline="", encoding="utf-8-sig") as dosya:
        yazici = csv.writer(dosya, delimiter=";")
        yazici.writerow(basliklar)
        for s in sonuclar:
            bos = [""] * (OLCUM_SAYISI - len(s["sureler"]))
            yazici.writerow(
                [s["site"]] + s["sureler"] + bos
                + [s["ortalama"], s["en_dusuk"], s["en_yuksek"]]
            )


def main():
    sonuclar = []
    for url in SITELER:
        print(f"\n{url} test ediliyor...")
        sureler = siteyi_test_et(url)
        if not sureler:
            print("  Bu site için hiç ölçüm alınamadı!")
            continue
        sonuclar.append({
            "site": url,
            "sureler": sureler,
            "ortalama": round(sum(sureler) / len(sureler)),
            "en_dusuk": min(sureler),
            "en_yuksek": max(sureler),
        })

    csv_kaydet(sonuclar)

    print("\n" + "=" * 66)
    print(f"{'Site':<30}{'Ortalama':>12}{'En Düşük':>12}{'En Yüksek':>12}")
    print("-" * 66)
    for s in sonuclar:
        print(f"{s['site']:<30}{s['ortalama']:>12}{s['en_dusuk']:>12}{s['en_yuksek']:>12}")
    print("=" * 66)

    toplam = sum(len(s["sureler"]) for s in sonuclar)
    print(f"Toplam {toplam} ölçüm yapıldı (süreler ms). Kayıt: {CSV_DOSYASI}")


if __name__ == "__main__":
    main()