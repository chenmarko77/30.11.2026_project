"""
user:
id:  
name: str
age: int


loot_owned: list[loot]
loot_borrowed: list[loot]
exchanges_get: list[Exchange]

loot
id: int
name: str
owner_id: int
qality: Enum(LootQuality)
quantity: int

owner: User
borrower: User


Exchange
id
owner_id
borrower_id
 loot_id

 
 owner: User
 borrower: User
 loot: Loot
"""