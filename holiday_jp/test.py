# -*- coding: utf-8 -*-
import datetime
from unittest import TestCase
from holiday_jp import HolidayJp


class HolidayJpTest(TestCase):
  """Test the holiday class."""

  def test_init(self):
    """Check that the class init correctly."""
    HolidayJp('1990-01-01') # support string
    HolidayJp(datetime.date(year=1990, month=1, day=1)) # date
    HolidayJp(datetime.datetime(1990, 1, 1, 10, 30)) # datetime
    # datetime is normalized to a date object
    from_datetime = HolidayJp(datetime.datetime(2018, 10, 18, 23, 59))
    self.assertEqual(datetime.date(year=2018, month=10, day=18), from_datetime.date_obj)
    self.assertEqual(from_datetime.is_business_day, True)
    with self.assertRaises(ValueError):
      HolidayJp('Banana') # but not banana

  def test_is_holiday(self):
    """Check that is_holiday is working as expected."""
    # first day of the year is holiday and business day so don't come to office
    one_holiday_date = HolidayJp('1990-01-01')
    self.assertEqual(one_holiday_date.is_holiday, True)
    # today is working day as I'm in office
    not_holiday_date = HolidayJp('2018-10-18')
    self.assertEqual(not_holiday_date.is_holiday, False)
    self.assertEqual(not_holiday_date.is_business_day, True)
    # but 20 is weekend not holiday but don't come to office
    not_business_date = HolidayJp('2018-10-20')
    self.assertEqual(not_business_date.is_holiday, False)
    self.assertEqual(not_business_date.is_business_day, False)

  def test_other_data_holiday(self):
    """Check that the data are correctly initialized."""
    one_holiday_date = HolidayJp('1990-01-01')
    self.assertEqual(one_holiday_date.week, '月')
    self.assertEqual(one_holiday_date.week_en, 'Monday')
    self.assertEqual(one_holiday_date.name, '元日')
    self.assertEqual(one_holiday_date.name_en, "New Year's Day")
    self.assertEqual(one_holiday_date.is_business_day, True)

  def test_other_data_not_holiday(self):
    """Check that for not holiday the data are empty."""
    not_holiday_date = HolidayJp('2018-10-18')
    self.assertEqual(not_holiday_date.week, '')
    self.assertEqual(not_holiday_date.week_en, '')
    self.assertEqual(not_holiday_date.name, '')
    self.assertEqual(not_holiday_date.name_en, '')

  def test_custom_holiday(self):
    """Check that I can overwrite and add custom holiday."""
    # default is not holiday
    not_holiday_date = HolidayJp('2018-10-01')
    self.assertEqual(not_holiday_date.is_holiday, False)

    from holiday_jp.holidays import HolidayDataset
    my_holiday = HolidayDataset.HOLIDAYS

    my_holiday.update({'2018-10-01': {
        'week': '月',
        'week_en': 'Monday',
        'name': '誕生日',
        'name_en': 'Birthday',
    }})

    class MyHolidayJp(HolidayJp):
      # overwrite the holiday dataset
      HOLIDAY_DATASET = my_holiday

    new_holiday_date = MyHolidayJp('2018-10-01')
    self.assertEqual(new_holiday_date.is_holiday, True)

  def test_between(self):
    """Check that I can retrieved holiday date between 2 dates."""
    # add a full width date to test the normalization
    holidays = HolidayJp.between('２００９−０１−０１', '2009-01-31')
    new_year_day = holidays[0]
    self.assertEqual(datetime.date(year=2009, month=1, day=1), new_year_day.date_obj)
    self.assertEqual('元日', new_year_day.name)
    self.assertEqual("New Year's Day", new_year_day.name_en)
    self.assertEqual('木', new_year_day.week)

    self.assertEqual(datetime.date(year=2009, month=1, day=12), holidays[1].date_obj)
    self.assertEqual('成人の日', holidays[1].name)

    holidays = HolidayJp.between(datetime.date(year=2008, month=12, day=23), datetime.date(year=2009, month=1, day=12))

    self.assertEqual(datetime.date(year=2008, month=12, day=23), holidays[0].date_obj)
    self.assertEqual(datetime.date(year=2009, month=1, day=1), holidays[1].date_obj)
    self.assertEqual(datetime.date(year=2009, month=1, day=12), holidays[2].date_obj)

  def test_other_date_format(self):
    """Check that we can overwrite the default date format."""
    class MyHolidayJp(HolidayJp):
      # overwrite the date format
      DATE_FORMAT = '%d-%m-%Y'
    # check init
    not_holiday_date = MyHolidayJp('28-09-2019')
    # and this format
    MyHolidayJp('28-9-2019')

    self.assertEqual(not_holiday_date.is_holiday, False)

    # and between
    holidays = MyHolidayJp.between('23-12-2008', '12-1-2009')

    self.assertEqual(datetime.date(year=2008, month=12, day=23), holidays[0].date_obj)

  def test_between_error(self):
    """Check that dates have a correct range."""
    with self.assertRaises(ValueError):
      holidays = HolidayJp.between('2020-01-01', '2009-01-31')

  def test_year_holidays(self):
    """Check that the year call is correct."""
    # let's take 2019 as there's more holidays due to Era changes.
    one_year_holiday = HolidayJp.year_holidays(2019)
    self.assertEqual(len(one_year_holiday), 22)

  def test_month_holidays(self):
    """Check the Golden week holidays."""
    gw_holiday = HolidayJp.month_holidays(2020, 5)
    # only 4 days for golden week need to take day off!
    self.assertEqual(len(gw_holiday), 4)

  def test_check_substitute_true(self):
    """Check that a substitute holiday is detected.

    2023-01-02 is 元日 振替休日 as the new year day (2023-01-01) fell on a Sunday.
    """
    holiday = HolidayJp('2023-01-02')
    self.assertTrue(holiday.is_substitute_holiday)
    self.assertTrue(holiday._check_substitute())

  def test_check_substitute_false(self):
    """Check that a normal holiday is not a substitute holiday."""
    holiday = HolidayJp('2023-01-01')
    self.assertTrue(holiday.is_holiday)
    self.assertFalse(holiday.is_substitute_holiday)
    self.assertFalse(holiday._check_substitute())

    random_date = datetime.date(2023, 2, 15)
    self.assertFalse(HolidayJp(random_date)._check_substitute())

  def test_which_are_holiday(self):
    """Check that which_are_holiday only returns the holiday dates."""
    # mix of string, date and datetime objects
    holidays = HolidayJp.which_are_holiday([
      '2020-01-01',
      '2020-10-22',
      datetime.date(year=2020, month=1, day=2),
      datetime.datetime(2020, 5, 4),  # Children's Day, a holiday
    ])
    # 2020-01-02 and 2020-05-04 are holidays, the others are not
    self.assertEqual(len(holidays), 2)
    self.assertEqual(datetime.date(year=2020, month=1, day=1), holidays[0].date_obj)
    self.assertEqual('元日', holidays[0].name)
    self.assertEqual(datetime.date(year=2020, month=5, day=4), holidays[1].date_obj)
    # each returned object is a holiday
    for holiday in holidays:
      self.assertEqual(holiday.is_holiday, True)

    # no holiday in the list
    no_holiday = HolidayJp.which_are_holiday(['2018-10-18', '2018-10-22'])
    self.assertEqual(len(no_holiday), 0)

  def test_is_there_holiday(self):
    """Check that is_there_holiday returns a boolean."""
    self.assertEqual(HolidayJp.is_there_holiday(['2020-01-01', '2020-10-22']), True)
    self.assertEqual(HolidayJp.is_there_holiday(['2018-10-18', datetime.date(year=2018, month=10, day=22)]), False)
    self.assertEqual(HolidayJp.is_there_holiday([]), False)
