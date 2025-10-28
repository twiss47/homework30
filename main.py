from collections import namedtuple
import time

#namedtuple


Person = namedtuple('Person','name age email')

p1 = Person('twis','15','azamchikeshmurodov@gmail.com')

print(p1.name)
time.sleep(0.3)
print(p1.age)
time.sleep(0.3)
print(p1.email)



Product = namedtuple('Product',['name','price','color'])

iphone = Product('iphone 17 pro max','15000$','orange')


print(iphone._asdict())



Cars = namedtuple('Cars',['name','price','color'],defaults=['125000$','black'])

porsche = Cars('porsche 911','150000$','silver')
porsche_912 = Cars('porsche912')
print(porsche_912)


porsche_dict_data = porsche._asdict()

print(porsche_dict_data.get('color'))
print(porsche_dict_data.get('speed limit','Not found'))



