#!/usr/bin/env python3

import sys
import ipaddress
import requests

def detect(ip):
    try:
        ipaddress.ip_address(ip)
    except ValueError:
        print("Geçersiz IP adresi!")
        return

    url = f"https://ipwho.is/{ip}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if not data.get("success", False):
            print("IP bilgisi alınamadı.")
            return

        print(f"\nIP: {ip}")
        print(f"Ülke: {data.get('country_name', 'Bilinmiyor')}")
        print(f"Şehir: {data.get('city', 'Bilinmiyor')}")
        print(f"ISP: {data.get('org', 'Bilinmiyor')}")
        print("İşletim sistemi: Tespit edilemiyor")

    except requests.RequestException as e:
        print(f"Bağlantı hatası: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: netle <IP>")
        sys.exit(1)

    detect(sys.argv[1])
