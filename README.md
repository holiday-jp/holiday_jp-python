 [![PyPI version](https://img.shields.io/pypi/v/holiday-jp.svg)](https://pypi.org/project/holiday-jp/)
 [![PyPI downloads](https://img.shields.io/pypi/dm/holiday-jp.svg)](https://pypi.org/project/holiday-jp/)
 [![GitHub release](https://img.shields.io/github/release/holiday-jp/holiday_jp-python.svg)](https://github.com/holiday-jp/holiday_jp-python/releases)

# holiday_jp-python

Python 3+ 向けの日本の祝日ライブラリ
データセットは https://github.com/holiday-jp/holiday_jp を使用しています。

English version: [README_EN.md](README_EN.md)

## インストール

> pip3 install holiday-jp

### 貢献する場合

Python 3.x の環境でビルドします。

#### クローンまたはソースのダウンロード
> git clone https://github.com/holiday-jp/holiday_jp-python

#### テスト
> python3 -m unittest holiday_jp.test

OR

> make test

#### ビルド
> python3 setup.py sdist

OR

> make build

パッケージがビルドされ、`dist/` ディレクトリに出力されます。

### 代替のインストール方法

リリースをダウンロードして以下のようにインストールします:
pip3 install holiday_jp-xxx.tar.gz

## 使い方

```python
from holiday_jp import HolidayJp
# 文字列の日付 (YYYY-MM-DD) の場合
if HolidayJp('1990-01-01').is_holiday:
  print('True')

import datetime
from holiday_jp import HolidayJp
# date オブジェクトの場合
if HolidayJp(datetime.date.today()).is_holiday:
  print('False')
else:
  print('True')

# datetime オブジェクトの場合（date に正規化されます）
if HolidayJp(datetime.datetime.now()).is_holiday:
  print('False')
else:
  print('True')

# between は 2 つの日付の間にある祝日をリストで返します
holidays = HolidayJp.between('2009-01-01', '2009-01-31')
new_year_day = holidays[0]
self.assertEqual(datetime.date(year=2009, month=1, day=1), new_year_day.date_obj)
self.assertEqual('元日', new_year_day.name)

# date オブジェクトでも指定可能
holidays = HolidayJp.between(datetime.date(year=2008, month=12, day=23), datetime.date(year=2009, month=1, day=12))
```

### 年・月ごとの祝日を取得する

```python
from holiday_jp import HolidayJp

# 特定の年の祝日一覧を取得
holidays_2024 = HolidayJp.year_holidays(year=2024)

# 特定の月の祝日一覧を取得
holidays_may_2024 = HolidayJp.month_holidays(year=2024, month=5)
```

### 日付のリストに祝日が含まれるか確認する

```python
from holiday_jp import HolidayJp

# リストの中のどれかが祝日なら True
HolidayJp.is_there_holiday(['2020-01-01', '2020-10-22'])  # True

# 祝日のみHolidayJpオブジェクトのリストとして返す
holidays = HolidayJp.which_are_holiday(['2020-01-01', '2020-10-22'])
# [HolidayJp<2020-01-01>]
```

どちらも文字列・`datetime.date`・`datetime.datetime` オブジェクトを受け付けます。

### 祝日の属性

`HolidayJp` のインスタンスは以下の属性を持ちます:

- `date_obj`: 日付 (`datetime.date`)
- `week` / `week_en`: 曜日（日本語 / 英語）
- `name` / `name_en`: 祝日の名前（日本語 / 英語）
- `is_holiday`: 祝日かどうか
- `is_business_day`: 営業日（月〜金）かどうか

### カスタマイズ

`HolidayJp` を継承して挙動をカスタマイズできます。

```python
# 日付フォーマットを上書きする（デフォルトは '%Y-%m-%d'）
class MyHolidayJp(HolidayJp):
  DATE_FORMAT = '%d-%m-%Y'

MyHolidayJp('28-09-2019')

# 独自のデータセットで祝日を上書き・追加する
class MyOtherHolidayJp(HolidayJp):
  HOLIDAY_DATASET = my_holiday  # HolidayDataset.HOLIDAYS と同じ形式の dict
```

詳細な使い方はユニットテスト `holiday_jp/test.py` を参照してください。

## 貢献

バグ報告や新機能の提案は GitHub のイシュートラッカーまで。プルリクエストも歓迎します。

## ライセンス

このプロジェクトは MIT License の下で公開されています。詳細は [LICENSE](https://github.com/holiday-jp/holiday_jp-python/blob/master/LICENSE) を参照してください。
