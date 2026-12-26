def total(galleons, sickles, knuts):
    return (galleons * 17 + sickles) * 29 +knuts

coins=[100, 50, 25]

print( total (*coins), "Knuts")
#Use "*" to unpact the list of coins. 
# alternative code was print(total(coin[0], coin[1],coin[2]), "Knuts")

dictionarys={
    "galleons":100,
    "sickles":50,
    "knuts":25,    
}

print(total(**dictionarys), "Knuts")
# same as using print(total(galleons=100, sickles=50, knuts=25), "Knuts")