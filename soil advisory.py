# soil advisory system
ph =float(input("enter soil ph(0-14)"))

if 0<ph<14:
    print("invalid ph value! must be within the range")
    if ph<5.5:
        soil_type="acidic"
AI="add agricultural lime;suitable for crops like potatoes and pineapple"
if 5.6<ph<7.5:
    soil_type="neutral"        
AI="ideal for most crops sucha as maize,beans and vegetables"
if ph>7.5:
    soil_type="alkaline"
AI="add organic matter or sulfur,suitable for barley and cabbage"
print("soil ph:",ph)
print("soil type:",soil_type)
print("AI advice:",AI)        