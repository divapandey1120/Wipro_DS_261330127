hourly_rate = 0.51
daily_cost = hourly_rate * 24
weekly_cost = daily_cost * 7
monthly_cost = daily_cost * 30
budget = 918
days_budget = budget / daily_cost

print(f"Cost to operate one server per day: ${daily_cost:.2f}")
print(f"Cost to operate one server per week: ${weekly_cost:.2f}")
print(f"Cost to operate one server per month: ${monthly_cost:.2f}")
print(f"Number of days one server can be operated with ${budget}: {int(days_budget)}")
