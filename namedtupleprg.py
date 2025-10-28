from collections import namedtuple

prd=namedtuple('product',['id','name','price'])
p1=product(100,'desktop',56000)
print(p1.name)