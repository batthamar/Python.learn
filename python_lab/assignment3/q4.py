numbers=[23,34,55]
bignum=""
numsorted=sorted(numbers,reverse=True)
for i in numsorted:
    bignum=bignum+str(i)
print(bignum)