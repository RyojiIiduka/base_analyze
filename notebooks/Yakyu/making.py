import time
import csv
import requests
from bs4 import BeautifulSoup

TOP_URL = "https://draft-repo.com/blog-entry-6449.html"

# 1. 選手一覧ページからリンクを取得
response = requests.get(TOP_URL)
soup = BeautifulSoup(response.text, 'html.parser')

player_links = []
for a_tag in soup.select('table a'): 
    player_text = a_tag.text.strip()
    # 「投」で終わる選手だけを抽出
    if player_text.endswith("投"):
        href = a_tag.get('href')
        if href and "blog-entry" in href:
            player_links.append((player_text, href))

# --------------------------------------------------
# ★ここがポイント：取得したリンクの「先頭3人分だけ」に切り取る
test_links = player_links[:3]
# --------------------------------------------------

all_data = []
header = ["選手名", "大会名", "試合・回戦", "回数", "被安", "奪三", "四死", "失点", "球速など"]

# 最初から3人分だけが入った「test_links」でループを回す
for player_name, link in test_links:
    print(f"【テスト取得】{player_name} のデータを取得中... ({link})")
    
    # 念のため2秒待機（様子見なので慎重に）
    time.sleep(2) 