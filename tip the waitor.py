def total_calc(bill_amount, tip_percentage):
    total = bill_amount * (1 + tip_percentage / 100)
    total = round(total, 2)
    print(f"please pay: ${total}")
total_calc(150, 40)  