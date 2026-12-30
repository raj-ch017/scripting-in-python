"""

Course 1, Project: Working with Dates

Write four functions using the datetime module:

1. days_in_month  - the number of days in a given month
2. is_valid_date  - whether a year, month and day make a real date
3. days_between   - the number of days from one date to another
4. age_in_days    - a person's age today, in days

Invalid dates, and dates in the wrong order, give 0 for the last two.

Author: Rajdeep Chakraborty (@raj-ch017)

"""

import datetime

def days_in_month(year,month):
    """
    
    inputs:
      
      * year  - an integer between datetime.MINYEAR and datetime.MAXYEAR representing the year
      * month - an integer between 1 and 12 representing the month

    outputs:
      
      The number of days in the input month.
      
    """
    day = 1
    if (month==12):
        return 31
    else:
        month2 = month + 1
        first_day = datetime.date(year,month,day)
        next_first_day = datetime.date(year,month2,day)
        diff = next_first_day - first_day
        return diff.days

def is_valid_date(year,month,day):
    """
    
    inputs:
      
      * year  - an integer representing the year
      * month - an integer representing the month
      * day   - an integer representing the day

    outputs:
      
      * True if year-month-day is a valid date and False otherwise
      
    """
    if((year < datetime.MINYEAR) or (year > datetime.MAXYEAR) or (month > 12) or (day > 31) or (month < 1) or (day < 1)):
        return False
        
    year_val = year
    month_val = month
    day_val = day
    
    num_days = days_in_month(year_val, month_val)
    
    if (day_val > num_days):
        return False
        
    else:
        return True

def days_between(year1,month1,day1,year2,month2,day2):
    """
    
    inputs:
      
      * year1  - an integer representing the year of the first date
      * month1 - an integer representing the month of the first date
      * day1   - an integer representing the day of the first date
      * year2  - an integer representing the year of the second date
      * month2 - an integer representing the month of the second date
      * day2   - an integer representing the day of the second date
      
    outputs:
      
      The number of days from the first date to the second date.
      Returns 0 if either date is invalid or the second date is 
      before the first date.
      
    """
    
    if((is_valid_date(year1, month1, day1)) and (is_valid_date(year2, month2, day2))):
        
        date1 = datetime.date(year1,month1,day1)
        date2 = datetime.date(year2,month2,day2)
        diff = (date2 - date1).days
        
        if (diff < 0):
            return 0
            
        else:
            return diff
    else:
        return 0

def age_in_days(year,month,day):
    """
    
    inputs:
      
      * year  - an integer representing the birthday year
      * month - an integer representing the birthday month
      * day   - an integer representing the birthday day

    outputs:
      
      The age of a person, based on the input birthday as of today.
      Returns 0 if the input date is invalid or if the input
      date is in the future.
    
    """
    t_day = datetime.date.today()
    date_check = is_valid_date(year, month, day)
    
    if (date_check == False):
        return 0
        
    year_val = t_day.year
    month_val = t_day.month
    day_val = t_day.day
    
    diff = days_between(year, month, day, year_val, month_val, day_val)
    
    if (diff < 0):
        return 0
        
    return diff

if __name__ == "__main__":
    print(days_in_month(2020,2))
    print(is_valid_date(2020,7,32))
    print(days_between(2022,1,1,2022,4,1))
    print(age_in_days(2000,1,1))