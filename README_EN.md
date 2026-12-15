 [![PyPI version](https://img.shields.io/pypi/v/holiday-jp.svg)](https://pypi.org/project/holiday-jp/)
 [![PyPI downloads](https://img.shields.io/pypi/dm/holiday-jp.svg)](https://pypi.org/project/holiday-jp/)
 [![GitHub release](https://img.shields.io/github/release/holiday-jp/holiday_jp-python.svg)](https://github.com/holiday-jp/holiday_jp-python/releases)

# holiday_jp-python

Japanese holiday for Python 3+
using dataset from https://github.com/holiday-jp/holiday_jp

## 日本語

日本語版の README は [README.md](README.md) を参照してください。

## install

> pip3 install holiday-jp

### If you want to contribute
Build on linux with python 3.x

#### Clone the project or download the source
> git clone https://github.com/holiday-jp/holiday_jp-python

#### test
> python3 -m unittest holiday_jp.test

OR

> make test

Build command:
> python3 setup.py sdist

OR

> make build

It will build the package and be available in the dist/ directory

### alternative install

download the release and install this way:
pip3 install holiday_jp-xxx.tar.gz

## Usage

```python
from holiday_jp import HolidayJp
# with string date YYYY-MM-DD
if HolidayJp('1990-01-01').is_holiday:
  print('True')

import datetime
from holiday_jp import HolidayJp
# or date object
if HolidayJp(datetime.date.today()).is_holiday:
  print('False')
else:
  print('True')

# or datetime object (normalized to a date)
if HolidayJp(datetime.datetime.now()).is_holiday:
  print('False')
else:
  print('True')

# Between return holidays between 2 dates in text
holidays = HolidayJp.between('2009-01-01', '2009-01-31')
new_year_day = holidays[0]
self.assertEqual(datetime.date(year=2009, month=1, day=1), new_year_day.date_obj)
self.assertEqual('元日', new_year_day.name)

# Or date object
holidays = HolidayJp.between(datetime.date(year=2008, month=12, day=23), datetime.date(year=2009, month=1, day=12))
```

### Get holidays for a year or a month

```python
from holiday_jp import HolidayJp

# list of holidays for a given year
holidays_2024 = HolidayJp.year_holidays(2024)

# list of holidays for a given month
holidays_may_2024 = HolidayJp.month_holidays(2024, 5)
```

### Check holidays in a given list of dates

```python
from holiday_jp import HolidayJp

# is at least one of these dates a holiday?
HolidayJp.is_there_holiday(['2020-01-01', '2020-10-22'])  # True

# only the dates that are holidays, as HolidayJp objects
holidays = HolidayJp.which_are_holiday(['2020-01-01', '2020-10-22'])
# [HolidayJp<2020-01-01>]
```

Both methods accept strings, `datetime.date` and `datetime.datetime` objects.

### Holiday attributes

A `HolidayJp` instance exposes the following attributes:

- `date_obj`: the date (`datetime.date`)
- `week` / `week_en`: the weekday in Japanese / English (empty if not a holiday)
- `name` / `name_en`: the holiday name in Japanese / English (empty if not a holiday)
- `is_holiday`: True if the day is a national holiday
- `is_business_day`: True if the day is from Monday to Friday

### Customization

You can customize the behavior by subclassing `HolidayJp`.

```python
# overwrite the date format (default is '%Y-%m-%d')
class MyHolidayJp(HolidayJp):
  DATE_FORMAT = '%d-%m-%Y'

MyHolidayJp('28-09-2019')

# overwrite or add holidays with your own dataset
class MyOtherHolidayJp(HolidayJp):
  HOLIDAY_DATASET = my_holiday  # a dict like HolidayDataset.HOLIDAYS
```

For more usage check the unit test holiday_jp/test.py

## Contributing

Bug reports and feature requests on the GitHub issue tracker. Pull requests are welcome.

## License

This project is available under the MIT License. See the [LICENSE](https://github.com/holiday-jp/holiday_jp-python/blob/master/LICENSE) file for details.

