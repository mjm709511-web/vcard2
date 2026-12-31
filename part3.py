        }
        dial(dials, "Attack", "atk", 4, 99) { "" + (it + 1) + "ms" }
        dial(dials, "Release", "rel", 99, 99) { "" + (it + 1) + "ms" }
        dial(dials, "Threshold", "thr", 20, 60) { "" + (it - 60) + "dB" }
        dial(dials, "Slope", "slope", 9, 99) { "" + (it + 1) }
        dial(dials, "Softness", "soft", 100, 100) { "" + it + "%" }
        gate.addView(dials, lpMW(6))
        section("قسم الكرت الوهمي")
        row("طمر بي سي" to { preset(100, 8000, 1000, intArrayOf(-6, -4, 0, 6, 10, 12, 8)) },
            "كرت فضي" to { preset(100, 3000, 130, intArrayOf(-12, -8, -2, 4, 9, 12, 10)) })
        row("كرت أصلي" to { preset(100, 1500, 90, intArrayOf(4, 5, 1, 2, 4, 5, 2)) },
            "بدون صفير" to { preset(100, 400, 70, intArrayOf(-3, -1, 2, 3, 1, -6, -12), 0, 100) })
        val eqStart = col.childCount
        section("الإيكولايزر")
        val eq = LinearLayout(this)
        eq.layoutDirection = View.LAYOUT_DIRECTION_LTR
        eq.clipChildren = false
        val hz = arrayOf("125", "250", "500", "1k", "2k", "4k", "8k")
        for (b in 0..6) eq.addView(column(hz[b], "b" + b, 12, 24, 12), LinearLayout.LayoutParams(0, -2, 1f))
        col.addView(eq, lpMW(6))
        fun eqSet(vararg g: Int) {
            val e = getSharedPreferences("eq", MODE_PRIVATE).edit()
            for (b in 0..6) e.putInt("b" + b, g[b] + 12)
            e.apply()
            redraw.forEach { it() }
            pushFx()
        }
        row("مسطح" to { eqSet(0, 0, 0, 0, 0, 0, 0) }, "بيس" to { eqSet(10, 8, 4, 0, 0, 0, 0) }, "بيس قوي" to { eqSet(12, 12, 6, 0, -2, -2, -2) })
        row("حاد" to { eqSet(-4, -2, 0, 2, 6, 9, 10) }, "واضح" to { eqSet(-6, -3, 0, 3, 5, 3, 1) }, "مذيع" to { eqSet(5, 4, 0, 0, 3, 4, 2) })
        row("تلفون" to { eqSet(-12, -10, 2, 8, 6, -8, -12) }, "راديو" to { eqSet(-12, -6, 3, 6, 6, 0, -8) }, "V" to { eqSet(8, 5, -2, -5, -2, 5, 8) })
        row("دافي" to { eqSet(4, 5, 3, 0, -2, -3, -5) }, "مكتوم" to { eqSet(2, 2, 0, -4, -8, -12, -12) }, "صراخ" to { eqSet(-8, -4, 2, 8, 12, 10, 4) })
        eq.addView(column("Gain", "level", 24, 36, 24), LinearLayout.LayoutParams(0, -2, 1f))
        val eqPage = LinearLayout(this)
        eqPage.orientation = LinearLayout.VERTICAL
        while (col.childCount > eqStart) {
            val child = col.getChildAt(eqStart)
            col.removeViewAt(eqStart)
            eqPage.addView(child)
        }
        eqPage.setPadding(dp(8), dp(8), dp(8), dp(8))
        val only = android.widget.CheckBox(this)
        only.text = "المؤثرات على الأغاني بس"
        only.isChecked = fx("songfx", 0) == 1
        only.setOnCheckedChangeListener { _, on -> setFx("songfx", if (on) 1 else 0) }
        col.addView(only, lpMW(6))
        section("الثيمات")
        val themes = arrayOf(
            Triple("أسود", Color.rgb(18, 18, 18), Color.rgb(45, 45, 45)),
            Triple("فويس ميتر", Color.rgb(40, 54, 68), Color.rgb(66, 90, 110)),
            Triple("بنانا", Color.rgb(52, 48, 24), Color.rgb(105, 92, 30)),
            Triple("وردي غامق", Color.rgb(60, 18, 42), Color.rgb(120, 40, 85)))
        for (n in themes.indices) row(themes[n].first to {
            setFx("theme", n + 1)
            wm.removeView(root)
            panel = null
            showPanel()
        })
        row("صدام" to { setFx("theme", 5); wm.removeView(root); panel = null; showPanel() })
        val scroll = ScrollView(this)
        scroll.addView(col)
                  val tabs = LinearLayout(this)
                  fun tab(name: String, page: View) = tabs.addView(key(name) {
                      scroll.removeAllViews()
                      scroll.addView(page)
                  }, LinearLayout.LayoutParams(0, -2, 1f))
                  tab("Effects", col)
                  tab("Equalizer", eqPage)
        body.addView(scroll, FrameLayout.LayoutParams(-1, -1))
        root.addView(head, 0)
        root.addView(tabs)
        root.addView(body, LinearLayout.LayoutParams(-1, dp(420)))
        fun paint(v: View) {
            if (v is TextView) v.setTextColor(Color.BLACK)
            if (v is ViewGroup) for (n in 0 until v.childCount) paint(v.getChildAt(n))
        }
        paint(root)
        val pick = fx("theme", 5)
        if (pick > 0) {
            val look = arrayOf(
                intArrayOf(Color.rgb(18, 18, 18), Color.rgb(45, 45, 45)),
                intArrayOf(Color.rgb(40, 54, 68), Color.rgb(66, 90, 110)),
                intArrayOf(Color.rgb(52, 48, 24), Color.rgb(105, 92, 30)),
                intArrayOf(Color.rgb(60, 18, 42), Color.rgb(120, 40, 85)),
                          intArrayOf(Color.rgb(43, 43, 36), Color.rgb(225, 225, 225)))[pick - 1]
            root.background = Ui.rounded(look[0], dpf(12))
            fun skin(v: View) {
                if (v.tag == "box") return
                if (v is TextView) {
                    v.setTextColor(Color.WHITE)
                    v.setHintTextColor(Color.LTGRAY)
                    if (v.hasOnClickListeners() && v !is android.widget.CheckBox && v !is android.widget.EditText) v.background = Ui.rounded(look[1], dpf(8))
                              if (pick == 5 && v.hasOnClickListeners() && v !is android.widget.CheckBox && v !is android.widget.EditText) v.setTextColor(Color.BLACK)
                }
                if (v is ViewGroup) for (n in 0 until v.childCount) skin(v.getChildAt(n))
            }
            skin(root)
        }
        eqPage.tag = "box"
        eqPage.background = Ui.rounded(Color.rgb(40, 54, 68), dpf(8))
        fun teal(v: View) {
            if (v is TextView) v.setTextColor(Color.rgb(120, 230, 210))
            if (v is ViewGroup) for (n in 0 until v.childCount) teal(v.getChildAt(n))
        }
        teal(eqPage)
        val eqDials = LinearLayout(this)
        dial(eqDials, "Gain", "level", 24, 36) { "" + (it - 24) + "dB" }
        dial(eqDials, "Boost", "boost", 100, 8000) { "" + it + "%" }
        dial(eqDials, "طمر", "crush", 0, 1000) { "" + it + "%" }
        dial(eqDials, "Echo", "echo2", 0, 100) { "" + it }
        eqPage.addView(eqDials, 0)
        val meter = object : View(this) {
            val pen = android.graphics.Paint()
            var value = 0
            override fun onDraw(c: android.graphics.Canvas) {
                val w = width / 30f
                for (n in 0 until 30) {
                    pen.color = if (n * 100 / 30 >= value) Color.DKGRAY else if (n > 24) Color.RED else if (n > 18) Color.YELLOW else Color.GREEN
                    c.drawRect(n * w, 0f, n * w + w * 0.7f, height.toFloat(), pen)
                }
            }
            val tick = object : Runnable {
                override fun run() {
                    Engine.level { v -> post { value = v; invalidate() } }
                    postDelayed(this, 100)
                }
            }
            override fun onAttachedToWindow() {
                super.onAttachedToWindow()
                post(tick)
            }
            override fun onDetachedFromWindow() {
                removeCallbacks(tick)
                super.onDetachedFromWindow()
            }
        }
        eqPage.addView(meter, 1, LinearLayout.LayoutParams(-1, dp(16)))
        val bar4 = LinearLayout(this)
        bar4.setPadding(dp(8), dp(6), dp(8), dp(8))
        bar4.addView(key("Default") { preset(100, 100, 0, IntArray(7)) }, LinearLayout.LayoutParams(0, dp(36), 2f).apply { marginEnd = dp(8) })
        fun open(page: View, y: Int) {
            scroll.removeAllViews()
            scroll.addView(page)
            scroll.post { scroll.scrollTo(0, y) }
        }
        fun square(icon: String, onTap: () -> Unit) = bar4.addView(key(icon, onTap), LinearLayout.LayoutParams(dp(36), dp(36)).apply { marginEnd = dp(4) })
        square("🎚") { open(eqPage, 0) }
        square("🔊") { open(col, 0) }
        square("⚙") { open(col, gate.top) }
        square("📊") { open(eqPage, 0) }
        root.addView(bar4)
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
        button(cards, "طمر بي سي") { preset(100, 8000, 1000, intArrayOf(-6, -4, 0, 6, 10, 12, 8)) }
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
            slide("طمر الكارت", "crush", 0, 1000),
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
