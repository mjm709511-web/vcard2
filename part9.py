p9 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p9, encoding="utf-8").read()
a = "fun frame()"
assert s.count(a) == 1, a

# (الاسم، المضخم، الطمر، الإيكولايزر، الغامق)
groups = {
    "كروت فضية": [("فضي أصلي", 800, 250, "-4,-2,0,2,5,6,4", 0),
                  ("فضي حاد", 2000, 400, "-8,-6,-2,3,7,9,8", 0),
                  ("فضي ثقيل", 3000, 500, "4,3,0,2,5,7,5", 0)],
    "كروت طمر": [("طمر قوي", 6000, 700, "5,4,1,3,6,6,3", 0),
                 ("طمر مدمر", 20000, 1000, "8,7,4,5,8,8,6", 0),
                 ("طمر غامق", 10000, 850, "11,9,5,0,-2,-4,-6", 60)],
}
code = ""
for title, cards in groups.items():
    code += 'col.addView(Ui.label(this, "%s", 13f, Ui.MUTED, true), lpMW(8))\n' % title
    v = "cards%d" % len(code)
    code += "        val %s = LinearLayout(this)\n" % v
    for name, boost, crush, bands, dark in cards:
        code += ('        %s.addView(key("%s") { preset(100, %d, %d, intArrayOf(%s), dark = %d) },\n'
                 '            LinearLayout.LayoutParams(0, -2, 1f).apply { marginEnd = dp(4) })\n') % (v, name, boost, crush, bands, dark)
    code += "        col.addView(%s, lpMW(6))\n        " % v
s = s.replace(a, code + a)
open(p9, "w", encoding="utf-8").write(s)
