# 【1,000円以上の売上データだけを取り出すプログラム】

with open("sales.txt", "r", encoding="utf-8") as file:      # sales.txtを読み込みモードで開く
    lines = file.readlines()  # file.readlines(ファイル・リードラインズ：ファイルの内容を１行ずつ読み込む) sales.txtの内容を1行ずつ読み込み、linesという箱に入れる

filtered_sales = []     # filtered_sales（フィルタード・セールス：絞り込んだ売上データ） 条件に合った売上データを入れておく空のリスト

for line in lines:  # linesに入っている売上データを1行ずつ取り出す
    name, amount = line.strip().split(":")  # 商品名と金額を行の前後の余分な余白や改行を取り除き、「:」で分ける
    amount = int(amount.replace(",", "").replace("円", "").strip())  # replace（リプレイス：指定した文字を置き換える カンマと円を取り除き、金額を整数に変換する

    if amount >= 1000:  # もしamountの箱の中に入っている金額が1,000円以上なら
        filtered_sales.append(line)  # 条件に合った売上データを箱に追加する

with open("filtered_sales.txt", "w", encoding="utf-8") as file:  # filtered_sales.txt(フィルタード・セールス・テキスト：条件で絞り込んだ売上データのテキストファイル) というファイルを書き込みモードで開く
    file.writelines(filtered_sales)  # filtered_sales(フィルタード・セールス：条件で絞り込んだ売上データ) に入っている売上データをファイルに書き込む
