# 1. Boş bir set yarat və tipini çap et.
s = set()
print(type(s))

# 2. Bir neçə elementli set yarat (rəqəm və string qarışığı).
mixed = {10, "Python", 3.14, "AI"}
print(mixed)

# 3. Set-də duplicate elementlərin necə silindiyini göstər.
duplicates = [1, 2, 2, 3, 3, 3]
n = set(duplicates)
print(n)  

# 4. len() ilə set-in ölçüsünü tap.
m = {1, 2, 3, 4, 5}
print(len(m))

# 5. Set mutable-dirmi? (Bəli, dəyişdirilə biləndir)
s = {1, 2}
s.add(3)
print(s)

# 6. Set-də bir elementin olub olmadığını yoxla (in).
s = {"alma", "armud"}
print("alma" in s) 

# 7. Set-də index ilə elementə müraciət mümkündürmü? (Xeyr, unordered-dir)
s = {1, 2, 3}
# print(s[0])-da bu kod Error verecek

# 8. For loop ilə bütün elementləri çap et.
s = {10, 20, 30}
for element in s:
    print(element)

# 9. Set comprehension ilə 1-dən 10-a qədər cüt ədədləri yarat.
evens = {x for x in range(1, 11) if x % 2 == 0}
print(evens)


# 10. Set comprehension ilə ədədlərin kvadratlarını yarat.
squares = {x**2 for x in range(5)}
print(squares)


# 11. add() ilə yeni element əlavə et.
s = {1, 2}
s.add(3)
print(s)


# 12. update() ilə digər set-i əlavə et.
s1 = {1, 2}
s2 = {3, 4}
s1.update(s2)
print(s1)


# 13. update() ilə list və tuple elementlərini əlavə et.
s = {1}
my_list = [2, 3]
my_tuple = (4, 5)
s.update(my_list, my_tuple)
print(s)


# 14. remove() ilə mövcud elementi sil.
s = {1, 2, 3}
s.remove(2)
print(s)


# 15. discard() ilə silmə (element yoxdursa xəta vermir).
s = {1, 2}
s.discard(100)
print("Proqram davam edir...")


# 16. İki set-in kəsişməsini (intersection) tap.
a = {1, 2, 3}
b = {2, 3, 4}
print(a.intersection(b))


# 17. İki set-in birləşməsini (union) tap.
a = {1, 2}
b = {3, 4}
print(a.union(b))


# 18. Set difference tap.
a = {1, 2, 3}
b = {2, 3, 4}
print(a - b)


# 19. Symmetric difference ilə yalnız fərqli elementləri göstər.
a = {1, 2, 3}
b = {2, 3, 4}
print(a.symmetric_difference(b))


# 20. issubset() və issuperset() nümunəsi göstər.
kiçik = {1, 2}
böyük = {1, 2, 3, 4}
print(kiçik.issubset(böyük))
print(böyük.issuperset(kiçik))


# 21. Listdən unikal elementləri tapmaq.
l = [1, 1, 2, 2, 3]
unique = set(l)
print(unique)


# 22. Listdəki yalnız unique elementləri çap et.
my_list = [10, 20, 10, 30, 20]
print(list(set(my_list)))


# 23. Two sets-in disjoint olub olmadığını yoxla.
a = {1, 2}
b = {3, 4}
print(a.isdisjoint(b)) # True


# 24. Set-i frozenset-ə çevir və type() yoxla.
s = {1, 2, 3}
fs = frozenset(s)
print(type(fs))


# 25. Frozenset mutable-dirmi? (Xeyr, immutable-dır)
fs = frozenset([1, 2])
# fs.add(3)  Error verəcək


# 26. Boş dictionary yarat və type() yoxla.
d = {}
print(type(d))


# 27. Dictionary-ə 3 açar-dəyər cütü əlavə et.
d = {"ad": "Eli", "yaş": 25, "şəhər": "Bakı"}
print(d)


# 28. Duplicate açar (Sonuncu dəyər köhnəni əvəz edir).
d = {"a": 1, "a": 2}
print(d) # {"a": 2}


# 29. len() ilə dictionary ölçüsünü tap.
d = {"a": 1, "b": 2}
print(len(d))


# 30. Dictionary mutable-dirmi? (Bəli)
d = {"a": 1}
d["a"] = 100
print(d)


# 31. Mövcud açara görə dəyəri çap et.
d = {"brand": "Ford", "year": 1964}
print(d["brand"])


# 32. get() metodu ilə dəyər götürmək.
d = {"a": 1}
print(d.get("b", "Tapılmadı"))


# 33. Keys() və values() çap etmək.
d = {"x": 10, "y": 20}
print(d.keys())
print(d.values())


# 34. items() ilə cütləri çap etmək.
d = {"a": 1, "b": 2}
print(d.items())


# 35. in operator ilə açarı yoxlamaq.
d = {"ad": "Leyla"}
print("ad" in d)


# 36. update() ilə birləşdirmək.
d1 = {"a": 1}
d2 = {"b": 2}
d1.update(d2)
print(d1)


# 37. pop() ilə silmə və dəyəri götürmə.
d = {"a": 1, "b": 2}
val = d.pop("a")
print(val)


# 38. popitem() ilə sonuncu element.
d = {"a": 1, "b": 2}
item = d.popitem()
print(item)


# 39. setdefault() istifadəsi.
d = {"a": 1}
d.setdefault("b", 5)
print(d)


# 40. clear() ilə təmizləmək.
d = {"a": 1}
d.clear()
print(d)


# 41. Nested dictionary yarat.
users = {"u1": {"ad": "Anar"}, "u2": {"ad": "Vüsal"}}


# 42. Nested dictionary-dən dəyər çıxart.
print(users["u1"]["ad"])


# 43. Dictionary comprehension (1-5 kvadratlar).
squares = {x: x**2 for x in range(1, 6)}


# 44. Cüt açarlar üçün dictionary comprehension.
evens = {x: x**2 for x in range(10) if x % 2 == 0}


# 45. Max və Min dəyərlər.
d = {"a": 10, "b": 50, "c": 5}
print(max(d.values()), min(d.values()))


# 46. Açarları set-ə çevirmək.
d = {"a": 1, "b": 2}
s = set(d)
print(s)


# 47. Unikal dəyərlər setini tapmaq.
d = {"a": 1, "b": 2, "c": 1}
print(set(d.values()))


# 48. Müəyyən açarlar üzrə filtrasiya.
old = {"a": 1, "b": 2, "c": 3}
new = {k: old[k] for k in ["a", "c"]}


# 49. İki dictionary-ni birləşdirmək (**).
d1 = {"a": 1}
d2 = {"b": 2}
merged = {**d1, **d2}


# 50. Açarı yoxlayıb əlavə etmək.
d = {"a": 1}
if "b" not in d: d["b"] = 2


# 51. For loop ilə açar və dəyərləri çap etmək.
d = {"x": 100, "y": 200}
for k, v in d.items(): print(k, v)


# 52. Dəyərləri 10-a vurmaq (comprehension).
d = {"a": 1, "b": 2}
new_d = {k: v * 10 for k, v in d.items()}


# 53. Dictionary açarlarından set yaratmaq.
d = {"a": 1, "b": 2}
s = {k for k in d}


# 54. Dəyərləri filtrləmək.
d = {"a": 10, "b": 20}
filtered = {k: v for k, v in d.items() if v > 15}


# 55. Nested loop ilə çap etmək.
nested = {"d1": {"a": 1}, "d2": {"b": 2}}
for ok, iv in nested.items():
    for k, v in iv.items(): 
        print(ok, k, v)


# 56. Dictionary fromkeys ilə unikal siyahı.
l = [1, 2, 2, 3]
unique = list(dict.fromkeys(l))
print(unique)


# 57. Açarın dəyərini artırmaq.
d = {"x": 5}
d["x"] = d.get("x", 0) + 1


# 58. Dəyəri yoxlayıb əlavə etmək.
d = {"a": 1}
if d.get("b") is None: d["b"] = 2


# 59. Filtr edilmiş nested dictionary.
data = {"u1": {"age": 15}, "u2": {"age": 25}}
adults = {k: v for k, v in data.items() if v["age"] > 18}


# 60. Tezlik sayğacı (frequency counter).
items = ["alma", "alma", "armud"]
counter = {x: items.count(x) for x in set(items)}
print(counter)