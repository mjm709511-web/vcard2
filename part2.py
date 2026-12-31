        col.addView(bar(key, def, maxV) { v -> label.text = title + "  " + v + "%" }, lpMW(4))
        col.layoutParams = lpMW(12)
        return col
    }

    private fun preset(pitch: Int, boost: Int, crush: Int, bands: IntArray, dark: Int = 0, whistle: Int = 0) {
        val e = getSharedPreferences("eq", MODE_PRIVATE).edit()
        e.putInt("pitch", pitch).putInt("boost", boost).putInt("crush", crush).putInt("level", 24).putInt("dark", dark).putInt("whistle", whistle)
        for (b in 0..6) e.putInt("b" + b, bands[b] + 12)
        e.apply()
        redraw.forEach { it() }
        pushFx()
    }

    private var panel: View? = null

    private fun showPanel() {
        if (!Settings.canDrawOverlays(this)) {
            startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:" + packageName)))
            return
        }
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
        val title = Ui.label(this, "صنع بواسطة F_16", 14f, Color.BLACK, true)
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
        val pic = java.io.File(filesDir, "panelbg")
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
