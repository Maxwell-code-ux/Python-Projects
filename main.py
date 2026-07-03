cost_to_build_a_hovercraft = 2000000
selling_price_per_one = 3000000
monthly_insurance= 1000000
number_sold = int(input())

total_cost = int((cost_to_build_a_hovercraft * 10) + monthly_insurance) 
total_revenue = int(selling_price_per_one * number_sold)

fund = int(total_revenue - total_cost)

if fund > 0:
    print("Profit")
elif fund < 0:
    print("Loss")
elif fund == 0:
    print("Broke Even")