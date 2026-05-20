import math
people=int(input("how many people are there?  "))
n=int(input("how many hot dogs per person? "))

total=people*n
dogs_packs=math.ceil(total/10)
buns_packs=math.ceil(total/8)

dogs_left=dogs_packs*10-total
buns_left=buns_packs*8-total

print(f"\nhot dog packages needed: {dogs_packs}")
print(f"bun packages needed:     {buns_packs}")
print(f"hot dogs left over:      {dogs_left}")
print(f"buns left over:          {buns_left}")