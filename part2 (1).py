    private fun setFx(key: String, v: Int) {
        getSharedPreferences("eq", MODE_PRIVATE).edit().putInt(key, v).apply()
        pushFx()
    }

    private fun pushFx() {
        val p = FloatArray(22)
        p[13] = if (fx("revon", 0) == 1) fx("echo2", 0) / 100f else 0f
        p[14] = fx("gate", 0).toFloat()
        p[15] = fx("atk", 4) + 1f
        p[16] = fx("rel", 99) + 1f
        p[17] = fx("thr", 20) - 60f
        p[18] = fx("slope", 9) + 1f
        p[19] = fx("soft", 100) / 100f
        val room = fx("room", 3)
        p[20] = floatArrayOf(0.9f, 1.3f, 0.5f, 1.6f, 2f, 0.4f)[room]
        p[21] = floatArrayOf(0.75f, 0.7f, 0.5f, 0.85f, 0.8f, 0.35f)[room]
        p[0] = fx("boost", 100) / 100f
        p[1] = fx("dark", 0) / 100f
        p[12] = fx("whistle", 0) / 100f
        p[2] = fx("crush", 0) / 100f
        p[3] = fx("pitch", 100) / 100f
        p[4] = Math.pow(10.0, (fx("level", 24) - 24) / 20.0).toFloat()
        for (b in 0..6) p[5 + b] = (fx("b" + b, 12) - 12).toFloat()
        Engine.setFx(p)
    }

    private fun bar(key: String, def: Int, maxV: Int, show: (Int) -> Unit): SeekBar {
        val s = tintSeek(SeekBar(this))
        s.max = maxV
        s.progress = fx(key, def)
        show(s.progress)
        s.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
            override fun onProgressChanged(x: SeekBar?, v: Int, user: Boolean) { show(v); if (user) setFx(key, v) }
            override fun onStartTrackingTouch(x: SeekBar?) {}
            override fun onStopTrackingTouch(x: SeekBar?) {}
        })
        redraw.add { s.progress = fx(key, def) }
        return s
    }

    private fun column(name: String, key: String, def: Int, maxV: Int, zero: Int): View {
        val top = Ui.label(this, "", 11f, Ui.TEXT, true).apply { gravity = Gravity.CENTER }
        val s = bar(key, def, maxV) { v -> top.text = (v - zero).toString() }
        s.rotation = 270f
        s.setOnTouchListener { v, _ -> v.parent.requestDisallowInterceptTouchEvent(true); false }
        val box = FrameLayout(this)
        box.clipChildren = false
        box.addView(s, FrameLayout.LayoutParams(dp(170), dp(36), Gravity.CENTER))
        val col = LinearLayout(this)
        col.orientation = LinearLayout.VERTICAL
        col.clipChildren = false
        col.addView(top, lpMW(0))
        col.addView(box, lpMW(4).apply { height = dp(170) })
        col.addView(Ui.label(this, name, 11f, Ui.MUTED, true).apply { gravity = Gravity.CENTER }, lpMW(4))
        return col
    }

    private fun slide(title: String, key: String, def: Int, maxV: Int): View {
        val label = Ui.label(this, "", 14f, Ui.TEXT, true)
        val col = LinearLayout(this)
        col.orientation = LinearLayout.VERTICAL
        col.addView(label)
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
        row("طبيعي" to { preset(100, 100, 0, IntArray(7)) },
            "بنت" to { preset(135, 120, 0, intArrayOf(-6, -3, 0, 0, 2, 3, 2)) },
            "طفل" to { preset(155, 120, 0, intArrayOf(-8, -4, 0, 1, 2, 3, 1)) })
