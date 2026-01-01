actual_stock_value = 135 # le cours de l'action apple actuelle 
number_stock_first = 20 # le nombre d'action qu'il a acheter la premier fois  
stock_price_first = 60 # le prix qu'il a payer la premier fois qu'il a prix des actions 
number_stock_second = 10 
stock_price_second = 145 
stock_sold = 8 # nombre d'action qu'il a vendue 
sold_price = 120 # le prix unitaire des actions qu'il a vendu 

total_number_stock = number_stock_first + number_stock_second - stock_sold 
total_value = actual_stock_value * total_number_stock 
print("la valeur total du porte feuille d'action apple est ", total_value,"$")

total_spend_first = number_stock_first * stock_price_first 
total_spend_second = number_stock_second * stock_price_second  

average_buy_price = (total_spend_first + total_spend_second) / (number_stock_first + number_stock_second)
print("le prix moyen d'achat d'action apple est de ", average_buy_price,"$")

pnl_first = (actual_stock_value - stock_price_first) * number_stock_first
pnl_second = (actual_stock_value - stock_price_second) * number_stock_second 
pnl_sold = (sold_price - stock_price_first) * stock_sold 
total_pnl = pnl_first + pnl_second - pnl_sold 
print("le pnl total du compte titre est", total_pnl,"$")

french_taxes = total_pnl * 0.3 
total_pnl_after_french_taxes = total_pnl - french_taxes
print("gain net apres taxe en france =", total_pnl_after_french_taxes,"$") 

belgium_taxes = (total_pnl - 500) * 0.4 # le gain net aprés les 500 euros defiscalisé pour la taxation belge 
pnl_after_tax = total_pnl - belgium_taxes
print("gain net apres taxe en belgique =", pnl_after_tax,"$")

   

