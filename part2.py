        if (panel != null) return
        val wm = applicationContext.getSystemService(WINDOW_SERVICE) as android.view.WindowManager
        val lp = android.view.WindowManager.LayoutParams(
            dp(300), -2,
            android.view.WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
            android.view.WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,
            android.graphics.PixelFormat.TRANSLUCENT)
        val root = LinearLayout(this)
        root.orientation = LinearLayout.VERTICAL
        root.background = Ui.rounded(Color.WHITE, dpf(12))
        val head = LinearLayout(this)
        val title = Ui.label(this, "Settings  |  مصنوع بواسطة F_16", 14f, Color.BLACK, true)
        title.setPadding(dp(12), dp(10), dp(12), dp(10))
        head.addView(title, LinearLayout.LayoutParams(0, -2, 1f))
        val body = FrameLayout(this)
        fun key(name: String, onTap: () -> Unit) = Ui.label(this, name, 13f, Color.BLACK, true).apply {
            gravity = Gravity.CENTER
            setPadding(dp(10), dp(9), dp(10), dp(9))
            background = Ui.rounded(Color.rgb(230, 230, 230), dpf(8))
            setOnClickListener { onTap() }
        }
        var size = 0
        head.addView(key("⇲") {
            size = (size + 1) % 3
            lp.width = dp(intArrayOf(300, 230, 350)[size])
            body.layoutParams = LinearLayout.LayoutParams(-1, dp(intArrayOf(420, 290, 500)[size]))
            wm.updateViewLayout(root, lp)
        })
        head.addView(key("—") { body.visibility = if (body.visibility == View.VISIBLE) View.GONE else View.VISIBLE })
        head.addView(key("✕") { wm.removeView(root); panel = null })
        var sx = 0f
        var sy = 0f
        title.setOnTouchListener { _, e ->
            if (e.action == android.view.MotionEvent.ACTION_DOWN) {
                sx = e.rawX - lp.x
                sy = e.rawY - lp.y
            } else if (e.action == android.view.MotionEvent.ACTION_MOVE) {
                lp.x = (e.rawX - sx).toInt()
                lp.y = (e.rawY - sy).toInt()
                wm.updateViewLayout(root, lp)
            }
            true
        }
        val pic = java.io.File(filesDir, "panelbg" + fx("theme", 5))
        if (pic.exists()) {
            val img = ImageView(this)
            img.scaleType = ImageView.ScaleType.CENTER_CROP
            val o = android.graphics.BitmapFactory.Options()
            o.inSampleSize = 2
            img.setImageBitmap(android.graphics.BitmapFactory.decodeFile(pic.path, o))
                                  root.addView(img, LinearLayout.LayoutParams(-1, dp(150)))
        }
        val col = LinearLayout(this)
        col.orientation = LinearLayout.VERTICAL
        col.setPadding(dp(8), dp(8), dp(8), dp(8))
        fun row(vararg items: Pair<String, () -> Unit>) {
            val r = LinearLayout(this)
            for (i in items) r.addView(key(i.first, i.second), LinearLayout.LayoutParams(0, -2, 1f).apply { marginEnd = dp(4) })
            col.addView(r, lpMW(6))
        }
        row("ضخم" to { preset(70, 180, 15, intArrayOf(8, 7, 3, 0, 1, 1, -2)) },
            "غامض" to { preset(78, 180, 15, intArrayOf(4, 5, 0, -3, 1, 3, -4), 35) })
        col.addView(slide("طمر الكارت", "crush", 0, 1000))
        col.addView(slide("منع الصفير", "whistle", 0, 100))
        fun section(name: String) = col.addView(Ui.label(this, name, 13f, Ui.MUTED, true), lpMW(14))
        fun box(color: Int) = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(10), dp(8), dp(10), dp(8))
            tag = "box"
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
        val rev = box(Color.WHITE)
        rev.addView(Ui.label(this, "Effects", 15f, Color.BLACK, true).apply { gravity = Gravity.CENTER })
        rev.addView(Ui.label(this, "Audio Effects are high quality music enhancement effects created by the powerful audio engine in your sound device.", 10f, Color.BLACK, false))
        toggle(rev, "Enable Audio Effects", "revon")
        val names = arrayOf("Auditorium", "Ball Park", "Bathroom", "Cathedral", "Chapel", "Church", "Concert Hall", "Garage", "Haunted Cavern", "Indoor Arena", "Jazz Club")
        val group = LinearLayout(this)
        group.setPadding(dp(6), dp(6), dp(6), dp(6))
        group.background = Ui.rounded(Color.rgb(215, 215, 215), dpf(4))
        val left = LinearLayout(this)
        left.orientation = LinearLayout.VERTICAL
        left.addView(Ui.label(this, "Environment  |  Active Preset", 12f, Color.BLACK, false))
        val chosen = Ui.label(this, "", 12f, Color.BLACK, false)
        left.addView(chosen)
        val list = LinearLayout(this)
        list.orientation = LinearLayout.VERTICAL
        list.setBackgroundColor(Color.WHITE)
        val items = names.map { Ui.label(this, it, 12f, Color.BLACK, false) }
        fun mark() {
            val now = fx("room2", 8)
            chosen.text = names[now]
            for (n in items.indices) {
                items[n].setBackgroundColor(if (n == now) Color.BLACK else Color.WHITE)
                items[n].setTextColor(if (n == now) Color.WHITE else Color.BLACK)
            }
        }
        for (n in items.indices) {
            items[n].setPadding(dp(6), dp(3), dp(6), dp(3))
            items[n].setOnClickListener { setFx("room2", n); mark() }
            list.addView(items[n], lpMW(0))
        }
        val drop = ScrollView(this)
        drop.addView(list)
        drop.setOnTouchListener { v, _ -> v.parent.requestDisallowInterceptTouchEvent(true); false }
        for (item in items) item.setOnTouchListener { _, _ -> drop.parent.requestDisallowInterceptTouchEvent(true); false }
        left.addView(drop, LinearLayout.LayoutParams(-1, dp(110)))
        group.addView(left, LinearLayout.LayoutParams(0, -2, 1f))
        val right = LinearLayout(this)
        right.orientation = LinearLayout.VERTICAL
        right.setPadding(dp(8), 0, 0, 0)
        knob(right, "Effects Amount :", "echo2", 0, 100) { "" + it }
        right.addView(Ui.label(this, "0                    100", 11f, Color.BLACK, false))
        group.addView(right, LinearLayout.LayoutParams(0, -2, 1f))
        rev.addView(group, lpMW(4))
        rev.addView(key("Default") {
            setFx("room2", 8)
            setFx("echo2", 0)
            redraw.forEach { it() }
            mark()
        }, LinearLayout.LayoutParams(dp(100), -2))
        toggle(rev, "أسمع صوتي (حط سماعة)", "hear")
        mark()
        rev.post { mark() }
        val songs = LinearLayout(this)
        songs.orientation = LinearLayout.VERTICAL
        var last = ""
        fun play(x: SoundStore.Sound) { last = x.name; Engine.play(this, x) { err -> if (err != null) toast(err) } }
        fun load() {
            songs.removeAllViews()
            for (x in SoundStore.list(this)) songs.addView(key("▶ " + x.name) { play(x) }, lpMW(4))
        }
        row("تفله" to {
                val x = SoundStore.list(this).firstOrNull { it.name.contains("تفل") }
                if (x != null) play(x) else toast("أضف صوت اسمه تفله من زر ملف")
            })
        row("شغل" to { val x = SoundStore.list(this).firstOrNull { it.name == last }
                ?: SoundStore.list(this).firstOrNull()
            if (x != null) play(x) },
            "ملف" to { importFiles() },
            "وقف" to { Engine.stopSounds() })
        row("تحديث القائمة" to { load() })
        load()
        col.addView(songs, lpMW(4))
        row("طبيعي" to { preset(100, 100, 0, IntArray(7)) },
            "بنت" to { preset(135, 120, 0, intArrayOf(-6, -3, 0, 0, 2, 3, 2)) },
            "طفل" to { preset(155, 120, 0, intArrayOf(-8, -4, 0, 1, 2, 3, 1)) })
        val ids = intArrayOf(5, 4, 6)
        val idNames = arrayOf("صدام", "وردي غامق", "هيلو كيتي")
        val cur = maxOf(ids.indexOf(fx("theme", 5)), 0)
        col.addView(key(idNames[cur] + "  ⇕") {
            setFx("theme", ids[(cur + 1) % 3])
            wm.removeView(root)
            panel = null
            showPanel()
        }, lpMW(6))
        col.addView(slide("المضخم", "boost", 100, 8000))
        section("الأصوات والطمر")
        val gate = box(Color.rgb(200, 185, 80))
        toggle(gate, "Expander / NoiseGate", "gate")
        val dials = LinearLayout(this)
        fun dial(into: LinearLayout, name: String, key: String, def: Int, max: Int, show: (Int) -> String) {
            val t = Ui.label(this, "", 9f, Color.BLACK, true)
            t.gravity = Gravity.CENTER
            val d = object : View(this) {
                val pen = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG)
                var startY = 0f
                var startV = 0
                override fun onDraw(c: android.graphics.Canvas) {
                    val x = width / 2f
                    val y = height / 2f
                    val r = minOf(x, y) * 0.62f
                    val turn = fx(key, def).toFloat() / max
                    val dot = android.graphics.Paint(pen)
                    for (n in 0..16) {
                        val g = Math.toRadians(135.0 + n * 270.0 / 16)
                        dot.color = if (n <= turn * 16) Color.WHITE else Color.DKGRAY
                        c.drawCircle(x + (r * 1.4f * Math.cos(g)).toFloat(), y + (r * 1.4f * Math.sin(g)).toFloat(), r * 0.11f, dot)
                    }
                    pen.color = Color.rgb(35, 35, 35)
                    c.drawCircle(x, y, r, pen)
                    val g = Math.toRadians(135.0 + turn * 270.0)
                    pen.color = Color.WHITE
                    c.drawCircle(x + (r * 0.65f * Math.cos(g)).toFloat(), y + (r * 0.65f * Math.sin(g)).toFloat(), r * 0.15f, pen)
                }
                override fun onTouchEvent(e: android.view.MotionEvent): Boolean {
                    parent.requestDisallowInterceptTouchEvent(true)
                    if (e.action == android.view.MotionEvent.ACTION_DOWN) {
                        startY = e.rawY
                        startV = fx(key, def)
                    } else if (e.action == android.view.MotionEvent.ACTION_MOVE) {
                        val now = (startV + (startY - e.rawY) / dp(150) * max).toInt().coerceIn(0, max)
                        setFx(key, now)
                        t.text = show(now)
                        invalidate()
                    }
                    return true
                }
            }
            t.text = show(fx(key, def))
            val one = LinearLayout(this)
            one.orientation = LinearLayout.VERTICAL
            one.addView(d, LinearLayout.LayoutParams(-1, dp(48)))
            one.addView(t)
            one.addView(Ui.label(this, name, 9f, Color.BLACK, true).apply { gravity = Gravity.CENTER })
            into.addView(one, LinearLayout.LayoutParams(0, -2, 1f))
            redraw.add { d.invalidate() }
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
