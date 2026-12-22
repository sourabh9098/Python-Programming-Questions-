# Valid Date Checker in Python

Write a Python program to check whether a given date, month, and year represent a valid calendar date

The program should consider
- Months containing 31 days
- Months containing 30 days
- February containing 28 or 29 days
- Leap year condition 
- Valid year, month, and date range 

## Approach

1. Take date , month, and year as input .
2. Create two lists containing months with 31 and 30 days.
3. Check whether the year is greater than zero.
4. If the month is February, check whether the year is a leap year.
5. If the month has 31 days, validate the date against 31.
6. If the month has 30 days, validate the date against 30.
7. If the month is not valid, print an invalid date message.
8. Check that the date is between 1 and the maximum allowed days.


## Example Test Cases

| Date | Month | Year | Result |
|---:|---:|---:|---|
| 15 | 1 | 2025 | Valid Date |
| 31 | 4 | 2025 | Invalid Date |
| 29 | 2 | 2024 | Valid Date |
| 29 | 2 | 2025 | Invalid Date |
| 31 | 12 | 2025 | Valid Date |
| 0 | 5 | 2025 | Invalid Date |
| 15 | 13 | 2025 | Invalid Date |

## Important Concepts

- **Lists:** Used to store months based on their number of days.
- **Functions:** Used to validate the date.
- **Conditional Statements:** Used to check different month conditions.
- **Modulus Operator (%):** Used to identify leap years.
- **Membership Operator (`in`):** Checks whether a month exists in a particular list.