number_of_siblings, number_of_popsicles = map(int, input().split())

if number_of_popsicles % number_of_siblings == 0:
	
#display give away
    print("give away")
else:
	
#display eat them yourself 
    print("eat them yourself")