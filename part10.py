p10 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p10, encoding="utf-8").read()
a = "fun frame()"
assert s.count(a) == 1, a
s = s.replace(a, """col.addView(key("طمر بي سي (الأقصى)") {
            preset(100, 50000, 1000, intArrayOf(8, 7, 5, 7, 10, 11, 9))
        }, lpMW(6))
        """ + a)
open(p10, "w", encoding="utf-8").write(s)
