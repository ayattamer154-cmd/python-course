fruits = {
    "apple":130 , "avocado": 50 , "banana": 110 , "cantaloupe":50 ,
    "grapefruit": 60 , "honeydew melon": 50 , "kiwifruit":90 , "peach":60,
    "lemon": 15 , "lime": 20 , "nectarine":60 , "orange":80  ,
    "pear":100 ,"pineapple":50 , "plume": 70 , "strawberries":50 ,
    "tangerine": 50 , "watermelon": 80
} 
fruit =input("fruit: ").strip().lower() 
if fruit in fruits : 
    print (f"calorirs: {fruits[fruit]}")
