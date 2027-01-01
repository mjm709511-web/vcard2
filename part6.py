p6 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p6, encoding="utf-8").read()
a = "root.addView(bar4)"
assert s.count(a) == 1, a

eqs = [("Drum & Bass","8,6,3,-3,0,2,5"), ("Flat","0,0,0,0,0,0,0"), ("Rock","5,4,1,-2,0,3,5"),
       ("Pop","-1,1,3,4,2,0,-1"), ("Techno","7,5,0,-2,0,4,5"), ("Classical","3,2,0,0,0,2,3")]
presets = "\n".join('        eqP.addView(key("%s") { eqSet(%s) }, lpMW(4))' % e for e in eqs)

new = """val sections = LinearLayout(this)
        sections.setPadding(dp(8), dp(6), dp(8), 0)
        fun page() = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(8), dp(8), dp(8), dp(8))
            setBackgroundColor(Color.rgb(34, 10, 24))
            clipChildren = false
        }
        fun head(p: LinearLayout, t: String) =
            p.addView(Ui.label(this, t, 15f, Color.WHITE, true).apply { gravity = Gravity.CENTER }, lpMW(4))
        fun faders(p: LinearLayout, vararg items: View) {
            val r = LinearLayout(this)
            r.layoutDirection = View.LAYOUT_DIRECTION_LTR
            r.clipChildren = false
            for (v in items) r.addView(v, LinearLayout.LayoutParams(0, -2, 1f))
            p.addView(r, lpMW(8))
        }
        fun section(name: String, p: LinearLayout) {
            white(p)
            sections.addView(key(name) { open(p, 0) },
                LinearLayout.LayoutParams(0, -2, 1f).apply { marginEnd = dp(4) })
        }

        val eqP = page()
        head(eqP, "Graphic Equalizer")
        toggle(eqP, "تعطيل الإيكولايزر", "eqoff")
        val freq = arrayOf("125", "250", "500", "1k", "2k", "4k", "8k")
        faders(eqP, *Array(8) { n -> if (n < 7) column(freq[n], "b" + n, 12, 24, 12) else column("Level", "level", 24, 36, 24) })
__PRESETS__
        section("EQ", eqP)

        val mx = page()
        head(mx, "Surround Mixer")
        faders(mx, column("Volume", "boost", 100, 8000, 0), column("Bass", "bass", 12, 24, 12),
            column("Treble", "treble", 12, 24, 12), column("Mic dB", "mic", 60, 72, 60))
        toggle(mx, "Mute المايك", "mmute")
        section("Mixer", mx)

        val sp = page()
        head(sp, "Speaker Settings")
        toggle(sp, "Bass Boost", "bboost")
        toggle(sp, "أسمع صوتي (حط سماعة)", "hear")
        section("Speakers", sp)

        val cl = page()
        head(cl, "Clean-up")
        toggle(cl, "وضوح صوتي مع الطمر", "clear")
        toggle(cl, "Gate", "gate")
        faders(cl, column("منع الصفير", "whistle", 0, 100, 0))
        section("Clean-up", cl)

        root.addView(sections)
        """.replace("__PRESETS__", presets)

s = s.replace(a, new + a)
open(p6, "w", encoding="utf-8").write(s)
