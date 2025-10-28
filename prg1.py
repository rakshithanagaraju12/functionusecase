def return_month_days(month):
    if month in ['april','june','sept','november']:
        return 30
    elif month in ['jan','mar','may','july','august','october','december']:
        return 31
    else:
        return 28
print(return_month_days('june'.lower()))
  