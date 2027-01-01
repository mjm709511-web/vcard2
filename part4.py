def rep(f, old, new, n=1):
    p = "app/src/main/kotlin/com/mememic/app/" + f
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == n, old
    open(p, "w", encoding="utf-8").write(s.replace(old, new))

# فيدر وكتم المايك
rep("ShellService.kt", "m * mg", "m * mg * fxp.getOrElse(25) { 1f }", 2)
M = "MainActivity.kt"
rep(M, "val p = FloatArray(25)", """val p = FloatArray(26)
        p[25] = if (fx("mmute", 0) == 1) 0f else Math.pow(10.0, (fx("mic", 60) - 60) / 20.0).toFloat()""")

# بيئات EAX
env = [("Living Room",.3,.35),("Stone Room",.8,.75),("Hallway",.9,.6),("Cave",1.8,.85),
 ("Forest",1.4,.3),("Mountains",2,.4),("Plain",1.5,.2),("City",1.1,.45),("Sewer Pipe",.5,.88),
 ("Underwater",.25,.82),("Drugged",1.6,.87),("Dizzy",.65,.88),("Psychotic",.15,.89),
 ("Hangar",2,.86),("Carpeted Hallway",.9,.35),("Stone Corridor",1,.78),("Alley",1.1,.55),
 ("Quarry",1.7,.5),("Parking Lot",1.5,.65),("Generic",1,.6),("Padded Cell",.2,.2),
 ("Room",.5,.45),("Arena",1.9,.8)]
rep(M, '"Indoor Arena", "Jazz Club")', '"Indoor Arena", "Jazz Club", ' + ", ".join('"%s"' % e[0] for e in env) + ")")
rep(M, "2f, 0.4f)[room]", "2f, 0.4f, " + ", ".join("%sf" % e[1] for e in env) + ")[room]")
rep(M, "0.8f, 0.35f)[room]", "0.8f, 0.35f, " + ", ".join("%sf" % e[2] for e in env) + ")[room]")

# تبويب المكسر + إعدادات الإيكولايزر
eqs = {"Acoustic":"3,3,2,0,1,2,2","Chamber":"1,2,2,1,0,1,2","Classical":"3,2,0,0,0,2,3",
 "Disco":"6,5,1,0,2,4,3","Flat":"0,0,0,0,0,0,0","Heavy Metal":"6,4,-2,-3,1,5,6",
 "Latin":"4,2,0,-1,0,3,5","New Age":"2,2,0,-1,0,3,4","Pop":"-1,1,3,4,2,0,-1",
 "Rock":"5,4,1,-2,0,3,5","Techno":"7,5,0,-2,0,4,5","Vocal":"-4,-2,2,4,4,2,-1"}
presets = "\n".join('        vm.addView(key("EQ %s") { eqSet(%s) }, lpMW(4))' % kv for kv in eqs.items())
new = """val vm = LinearLayout(this)
        vm.orientation = LinearLayout.VERTICAL
        vm.setPadding(dp(8), dp(8), dp(8), dp(8))
        vm.setBackgroundColor(Color.rgb(12, 12, 12))
        vm.tag = "box"
        val strips = LinearLayout(this)
        strips.layoutDirection = View.LAYOUT_DIRECTION_LTR
        strips.clipChildren = false
        for (v in listOf(column("Mic dB", "mic", 60, 72, 60), column("Reverb", "echo2", 0, 100, 0),
                column("Bass", "bass", 12, 24, 12), column("Treble", "treble", 12, 24, 12),
                column("A1 dB", "level", 24, 36, 24)))
            strips.addView(v, LinearLayout.LayoutParams(0, -2, 1f))
        vm.addView(strips, lpMW(6))
        toggle(vm, "Mute المايك", "mmute")
        toggle(vm, "Gate", "gate")
        toggle(vm, "Reverb", "revon")
        toggle(vm, "Monitor (حط سماعة)", "hear")
__PRESETS__
        fun white(v: View) {
            if (v is TextView) v.setTextColor(Color.WHITE)
            if (v is android.widget.CheckBox) v.buttonTintList = android.content.res.ColorStateList.valueOf(Color.WHITE)
            if (v.hasOnClickListeners() && v !is android.widget.CheckBox) v.background = Ui.rounded(Color.rgb(45, 45, 45), dpf(6))
            if (v is ViewGroup) for (n in 0 until v.childCount) white(v.getChildAt(n))
        }
        white(vm)
        tabs.addView(key("Mixer") { open(vm, 0) }, LinearLayout.LayoutParams(0, -2, 1f))
        """.replace("__PRESETS__", presets)
a = 'bar4.addView(key("كرت فضي")'
rep(M, a, new + a)
