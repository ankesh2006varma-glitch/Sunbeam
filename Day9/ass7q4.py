#Q4.Given a list of prices, use map() to increase each price by 10%
prices=[1,2,3,4,5]
increment=lambda n:n+n*0.10
increment_list=list(map(increment,prices))
print(f"prices:{prices}")
print(f"increment prices:{increment_list}")
