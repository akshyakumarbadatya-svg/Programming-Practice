'''
Logic-1 > cigarParty
prev  |  next  |  chance
When squirrels get together for a party, they like to have cigars. A squirrel party is successful when the number of cigars is between 40 and 60, inclusive. Unless it is the weekend, in which case there is no upper bound on the number of cigars. Return true if the party with the given values is successful, or false otherwise.


cigarParty(30, false) → false
cigarParty(50, false) → true
cigarParty(70, true) → true
'''
# def cigar_party(cigar,is_weekend):
#     if cigar >= 40 and is_weekend == True:
#         return True 
#     else:
#         if cigar >= 40 and cigar <= 60 and is_weekend == False:
#             return True
#         else:
#             return False


# ?Another way

# def cigars_party(cigar,is_weekend):
#     if is_weekend:
#         return cigar >= 40
#     return cigar>=40 and cigar <=60