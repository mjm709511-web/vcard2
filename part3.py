        row("ضخم" to { preset(70, 180, 15, intArrayOf(8, 7, 3, 0, 1, 1, -2)) },
            "غامض" to { preset(78, 180, 15, intArrayOf(4, 5, 0, -3, 1, 3, -4), 35) })
        col.addView(slide("تضخيم", "boost", 100, 8000))
        col.addView(slide("طمر الكارت", "crush", 0, 200))
        col.addView(slide("منع الصفير", "whistle", 0, 100))
        fun section(name: String) = col.addView(Ui.label(this, name, 13f, Ui.MUTED, true), lpMW(14))
        fun box(color: Int) = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(10), dp(8), dp(10), dp(8))
            background = Ui.rounded(color, dpf(10))
            col.addView(this, lpMW(10))
        }
        fun knob(into: LinearLayout, name: String, key: String, def: Int, max: Int, show: (Int) -> String) {
            val t = Ui.label(this, "", 12f, Color.BLACK, true)
            into.addView(t, lpMW(6))
            into.addView(bar(key, def, max) { v -> t.text = name + "  " + show(v) }, lpMW(2))
        }
        fun toggle(into: LinearLayout, name: String, key: String) {
            val c = android.widget.CheckBox(this)
            c.text = name
            c.setTextColor(Color.BLACK)
            c.isChecked = fx(key, 0) == 1
            c.setOnCheckedChangeListener { _, on -> setFx(key, if (on) 1 else 0) }
            into.addView(c)
        }
        val gate = box(Color.rgb(200, 185, 80))
        toggle(gate, "Expander / NoiseGate", "gate")
        knob(gate, "Attack", "atk", 4, 99) { "" + (it + 1) + " ms" }
        knob(gate, "Release", "rel", 99, 99) { "" + (it + 1) + " ms" }
        knob(gate, "Threshold", "thr", 20, 60) { "" + (it - 60) + " dB" }
        knob(gate, "Slope", "slope", 9, 99) { "" + (it + 1) }
        knob(gate, "Softness", "soft", 100, 100) { "" + it + "%" }
        val rev = box(Color.WHITE)
        toggle(rev, "Enable Audio Effects", "revon")
        val names = arrayOf("Church", "Concert Hall", "Garage", "Haunted Cavern", "Indoor Arena", "Jazz Club")
        val chosen = Ui.label(this, "Active Preset: " + names[fx("room", 3)], 13f, Color.BLACK, true)
        rev.addView(chosen)
        for (n in names.indices) {
            val item = Ui.label(this, names[n], 13f, Color.BLACK, false)
            item.setPadding(dp(8), dp(6), dp(8), dp(6))
            item.setOnClickListener {
                setFx("room", n)
                chosen.text = "Active Preset: " + names[n]
            }
            rev.addView(item)
        }
        knob(rev, "Effects Amount", "echo2", 0, 100) { "" + it }
        rev.addView(key("Default") {
            setFx("room", 3)
            setFx("echo2", 0)
            chosen.text = "Active Preset: " + names[3]
            redraw.forEach { it() }
        }, lpMW(6))
        section("قسم الأغاني")
        val songs = LinearLayout(this)
        songs.orientation = LinearLayout.VERTICAL
        fun play(x: SoundStore.Sound) { Engine.play(this, x) { err -> if (err != null) toast(err) } }
        fun load() {
            songs.removeAllViews()
            for (x in SoundStore.list(this)) songs.addView(key("▶ " + x.name) { play(x) }, lpMW(4))
        }
        row("تفله" to {
                val x = SoundStore.list(this).firstOrNull { it.name.contains("تفل") }
                if (x != null) play(x) else toast("أضف صوت اسمه تفله من زر ملف")
            },
            "وقف" to { Engine.stopSounds() })
        row("ملف" to { importFiles() }, "تحديث" to { load() })
        load()
        col.addView(songs, lpMW(4))
        section("قسم الكرت الوهمي")
        row("طمر بي سي" to { preset(100, 8000, 200, intArrayOf(-6, -4, 0, 6, 10, 12, 8)) },
            "كرت فضي" to { preset(100, 3000, 130, intArrayOf(-12, -8, -2, 4, 9, 12, 10)) })
        row("كرت أصلي" to { preset(100, 1500, 90, intArrayOf(4, 5, 1, 2, 4, 5, 2)) },
            "بدون صفير" to { preset(100, 400, 70, intArrayOf(-3, -1, 2, 3, 1, -6, -12), 0, 100) })
        val scroll = ScrollView(this)
        scroll.addView(col)
        body.addView(scroll, FrameLayout.LayoutParams(-1, -1))
        root.addView(head, 0)
        root.addView(body, LinearLayout.LayoutParams(-1, dp(320)))
        fun paint(v: View) {
            if (v is TextView) v.setTextColor(Color.BLACK)
            if (v is ViewGroup) for (n in 0 until v.childCount) paint(v.getChildAt(n))
        }
        paint(root)
        wm.addView(root, lp)
        panel = root
    }

    private fun eqCard(): View {
        redraw.clear()
        val bands = LinearLayout(this)
        bands.layoutDirection = View.LAYOUT_DIRECTION_LTR
        bands.clipChildren = false
        val names = arrayOf("125", "250", "500", "1k", "2k", "4k", "8k")
        for (b in 0..6) bands.addView(column(names[b], "b" + b, 12, 24, 12), LinearLayout.LayoutParams(0, -2, 1f))
        bands.addView(column("Level", "level", 24, 36, 24), LinearLayout.LayoutParams(0, -2, 1f))
        val flat = IntArray(7)
        val loud = LinearLayout(this)
        val voices = LinearLayout(this)
        val cards = LinearLayout(this)
        val rp = LinearLayout(this)
        fun button(row: LinearLayout, name: String, onTap: () -> Unit) {
            val t = Ui.label(this, name, 13f, Ui.TEXT, true)
            t.gravity = Gravity.CENTER
            t.setPadding(0, dp(10), 0, dp(10))
            t.background = Ui.rounded(Ui.SURFACE2, dpf(10))
            t.setOnClickListener { onTap() }
            row.addView(t, LinearLayout.LayoutParams(0, -2, 1f).apply { marginEnd = dp(4) })
        }
        button(loud, "طمر حلو") { preset(100, 400, 45, intArrayOf(-4, -3, -1, 2, 4, 4, 2)) }
        button(loud, "طمر دافي") { preset(100, 350, 40, intArrayOf(2, 4, 1, 0, 2, 2, 0)) }
        button(loud, "طمر راديو") { preset(100, 500, 60, intArrayOf(-12, -6, 2, 6, 6, 0, -8)) }
        button(loud, "طمر قوي") { preset(100, 8000, 100, intArrayOf(-12, -8, 0, 4, 8, 12, 8)) }
        button(voices, "طبيعي") { preset(100, 100, 0, flat) }
        button(voices, "بنت") { preset(135, 120, 0, intArrayOf(-6, -3, 0, 0, 2, 3, 2)) }
        button(voices, "طفل") { preset(155, 120, 0, intArrayOf(-8, -4, 0, 1, 2, 3, 1)) }
        button(voices, "فخم") { preset(85, 130, 0, intArrayOf(4, 5, 1, -1, 1, 2, 0)) }
        button(voices, "وحش") { preset(70, 150, 20, intArrayOf(6, 6, 2, 0, -2, -3, -4)) }
        button(cards, "طمر بي سي") { preset(100, 8000, 200, intArrayOf(-6, -4, 0, 6, 10, 12, 8)) }
        button(cards, "كرت فضي") { preset(100, 3000, 130, intArrayOf(-12, -8, -2, 4, 9, 12, 10)) }
        button(cards, "كرت أصلي") { preset(100, 1500, 90, intArrayOf(4, 5, 1, 2, 4, 5, 2)) }
        button(cards, "ارتجاجي") { preset(75, 8000, 100, intArrayOf(12, 12, 6, 0, 2, 6, 10)) }
        button(rp, "بدون صفير") { preset(100, 400, 70, intArrayOf(-3, -1, 2, 3, 1, -6, -12), 0, 100) }
        button(rp, "صوت ضخم") { preset(70, 180, 15, intArrayOf(8, 7, 3, 0, 1, 1, -2)) }
        button(rp, "صوت غامض") { preset(78, 180, 15, intArrayOf(4, 5, 0, -3, 1, 3, -4), 35) }
        button(rp, "ضخم مطمر") { preset(72, 3000, 90, intArrayOf(8, 8, 3, 1, 5, 7, 3)) }
        val tools = LinearLayout(this)
        button(tools, "افتح البانل العائمة") { showPanel() }
        button(tools, "اختار خلفية") {
            startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
                addCategory(Intent.CATEGORY_OPENABLE)
                type = "image/*"
            }, 4712)
        }
        val view = card(
            sectionTitle("Equalizer"),
            tools.apply { layoutParams = lpMW(12) },
            bands.apply { layoutParams = lpMW(12) },
            loud.apply { layoutParams = lpMW(14) },
            voices.apply { layoutParams = lpMW(8) },
            cards.apply { layoutParams = lpMW(8) },
            rp.apply { layoutParams = lpMW(8) },
            slide("تضخيم", "boost", 100, 8000),
            slide("طمر الكارت", "crush", 0, 200),
            slide("غموض", "dark", 0, 100),
            slide("منع الصفير", "whistle", 0, 100)
        )
        val prefs = getSharedPreferences("eq", MODE_PRIVATE)
        if (!prefs.getBoolean("note14", false)) {
            preset(100, 400, 70, intArrayOf(-3, -1, 2, 3, 1, -6, -12), 0, 100)
            prefs.edit().putBoolean("note14", true).apply()
        }
        return view
    }

    private fun pollStatus""")
sub(M, "        if (requestCode == 4711) {", """        if (requestCode == 4712) {
            val uri = data?.data ?: return
            runCatching {
                contentResolver.openInputStream(uri)!!.use { i -> java.io.File(filesDir, "panelbg").outputStream().use { o -> i.copyTo(o) } }
            }.onSuccess { toast("تم، اقفل البانل وافتحها") }
            return
        }
        if (requestCode == 4711) {""")
