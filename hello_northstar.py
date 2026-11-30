weekly_sales = {
    "North":   14200,
    "South":    9100,
    "East":    16700,
    "West":    10800,
    "Central": 12400,
}

print("Total: ", sum(weekly_sales.values()))
print("length:", len(weekly_sales))
print("Minium value:", min(weekly_sales.values()))
print("Maxixmum value :", max(weekly_sales.values()))


count = len(weekly_sales)
total = sum(weekly_sales.values())
average = total/count 
print("Average: :",average)
print("________________________________________________")

print("Summary")
print("________________________________________________")

print(f"{'Name': <12} {'sales' :>12} {'Classification':<18}")
print("______________________________________________")

for name ,sales in weekly_sales.items():
    if sales >= average:
        print( f"{name: <12} {sales :>12,} {"is_above_average"}")
    else:
        print( f"{name: <12} {sales :>12,} {"is_below average"}")


with open("region_summary_report.txt", "w") as f:
    f.write("\n\n")
    f.write("    Regional Sales Report\n")
    f.write("_____________________________________________\n")
    f.write(f"{'Name': <12} {'sales' :>12} {'Classification':<18}\n")
    f.write("______________________________________________\n")
    for name ,sales in weekly_sales.items():
         if sales >= average:
           f.write( f"{name: <12} {sales :>12,} {"is_above_average"}\n")
         else:
           f.write( f"{name: <12} {sales :>12,} {"is_below average"}\n")
