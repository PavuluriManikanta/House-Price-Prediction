import csv, random

rates = {
 'Gachibowli':10750, 'HITEC City':12700, 'Madhapur':11080, 'Kondapur':9204,
 'Jubilee Hills':11100, 'Banjara Hills':12000, 'Somajiguda':10000,
 'Tellapur':7340, 'Miyapur':5300, 'Pocharam':4500, 'Uppal':6040,
 'Mokila':7800, 'Nanakramguda':10400, 'Kukatpally':5750,
 'Manikonda':7410, 'Shamshabad':6000, 'Adibatla':6800,
 'Patancheru':4700, 'Narsingi':7500, 'Kokapet':12500
}

with open('house_data.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Area','Bedrooms','Location','Price'])
    for _ in range(50):
        loc = random.choice(list(rates))
        sqft = random.randint(800, 3000)
        bhk = random.choice([1, 2, 3, 4])
        price = sqft * rates[loc]
        w.writerow([sqft, bhk, loc, price])
