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
    
    res = requests.get(link)
    p_soup = BeautifulSoup(res.text, 'html.parser')
    
    # ページ内にあるすべてのテーブルをチェック
    tables = p_soup.find_all('table')
    
    # 画像にあった「23夏(背番号1)」などの見出しテキスト（大会名）を一時保存する変数
    current_tournament = "不明な大会"
    
    for table in tables:
        table_text = table.text.strip()
        
        # テーブルの中に「回数」と「被安」が含まれていたら成績表とみなす
        if "回数" in table_text and "被安" in table_text:
            
            # テーブルの「直前にあるテキスト（大会名）」を取得する工夫
            # ※サイトの構造によって変わるため、微調整が必要な部分です
            prev_element = table.find_previous(['p', 'div', 'h3'])
            if prev_element:
                current_tournament = prev_element.text.strip()
            
            rows = table.find_all('tr')
            for row in rows:
                cols = [td.text.strip() for td in row.find_all(['td', 'th'])]
                
                # 「回数」「被安」などのヘッダー行や、防御率が書いてある合計行はスキップ
                if not cols or "回数" in cols[0] or "防" in cols[-1]:
                    continue
                
                # CSV用にデータを整形して追加
                # [選手名, 大会名, 相手・回戦, 回数, 被安, 奪三, 四死, 失点, 球速情報]
                all_data.append([player_name, current_tournament] + cols)

# 3人分のデータをCSVに出力
with open('test_pitchers_stats.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(all_data)

print("\n3人分のテスト出力が完了しました！ 'test_pitchers_stats.csv' を確認してください。")