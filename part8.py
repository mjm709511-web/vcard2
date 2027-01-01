p8 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p8, encoding="utf-8").read()
old = '"boost", 100, 8000'
assert old in s, old
s = s.replace(old, '"boost", 100, 50000')

a = "fun frame()"
assert s.count(a) == 1, a
s = s.replace(a, """val amps = LinearLayout(this)
        for ((name, value) in listOf("مضخم x100" to 10000, "x250" to 25000, "x500" to 50000, "طبيعي" to 100))
            amps.addView(key(name) { setFx("boost", value) },
                LinearLayout.LayoutParams(0, -2, 1f).apply { marginEnd = dp(4) })
        col.addView(amps, lpMW(6))
        """ + a)
open(p8, "w", encoding="utf-8").write(s)
