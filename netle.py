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

    url = f"https://ipapi.co/{ip}/json/"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        print(f"\nIP: {ip}")
        print(f"Ülke: {data.get('country_name', 'Bilinmiyor')}")
        print(f"Şehir: {data.get('city', 'Bilinmiyor')}")
        print(f"ISP: {data.get('org', 'Bilinmiyor')}")
        print("İşletim sistemi: Tespit edilemiyor")

    except requests.RequestException as e:
        print(f"Bağlantı hatası: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: ip-os-detector <IP>")
        sys.exit(1)

    detect(sys.argv[1])