def sub(f, old, new):
    p = "app/src/main/kotlin/com/mememic/app/" + f
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, old
    open(p, "w", encoding="utf-8").write(s.replace(old, new))

S, M = "ShellService.kt", "MainActivity.kt"
sub(S, "    private var policy: Any? = null", """    @Volatile private var fxp = floatArrayOf(1f, 0f, 0f, 1f, 1f)
    @Volatile private var coef = FloatArray(35) { if (it % 5 == 0) 1f else 0f }
    private val z1 = FloatArray(7)
    private val z2 = FloatArray(7)
    private val ring = FloatArray(4096)
    private var wp = 0
    private var ph = 0f
    private var env = 0f
    private var gate = 0f
    private var prev = 0f
    private var hp = 0f
    private var hpx = 0f
    private var hpPrev = 0f
    private var mp = 0f
              @Volatile private var lvl = 0f
              private var mon: android.media.AudioTrack? = null
              private val dry = FloatArray(16384)
    private val rooms = intArrayOf(43, 67, 97, 251).map { FloatArray(SR * it / 500) }
    private var gEnv = 0f
    private val at = IntArray(4)
    private var lp1 = 0f
    private var lp2 = 0f

    private fun setFx(p: FloatArray) {
        val c = FloatArray(35)
        for (b in 0..6) {
            val a = Math.pow(10.0, p[5 + b] / 40.0)
            val om = 2 * Math.PI * (125 shl b) / SR
            val al = Math.sin(om) / 2.8
            val a0 = 1 + al / a
            val mid = -2 * Math.cos(om) / a0
            c[b * 5] = ((1 + al * a) / a0).toFloat()
            c[b * 5 + 1] = mid.toFloat()
            c[b * 5 + 2] = ((1 - al * a) / a0).toFloat()
            c[b * 5 + 3] = mid.toFloat()
            c[b * 5 + 4] = ((1 - al / a) / a0).toFloat()
        }
        coef = c
        fxp = p
    }

    private fun tap(d: Float): Float {
        val pos = wp - (d * 960f + 1f) + 4096f
        val i = pos.toInt()
        val f = pos - i
        return ring[i and 4095] * (1f - f) + ring[(i + 1) and 4095] * f
    }

    private var policy: Any? = null""")
sub(S, "                TX_STATUS ->", """                20 -> { setFx(data.createFloatArray()!!); reply?.writeInt(0) }
                          21 -> reply?.writeInt((lvl * 100).toInt())
                TX_STATUS ->""")
sub(S, "                var s = acc[i].toInt() + rnd.nextInt(7) - 3", """                val p = fxp
                val c = coef
                val ws = p.getOrElse(12) { 0f }
                env = maxOf(kotlin.math.abs(acc[i]), env * 0.9995f)
                gate += ((if (env < 500f + 900f * ws) 0f else 1f) - gate) * 0.004f
                var x = acc[i] * gate
                if (p.getOrElse(14) { 0f } > 0f) {
                    val mag = kotlin.math.abs(acc[i].toFloat())
                    val ms = if (mag > gEnv) p[15] else p[16]
                    gEnv += (mag - gEnv) * minOf(1f, 1000f / (ms * SR))
                    val d = p[17] - 20f * kotlin.math.log10(gEnv / 32768f + 0.000001f)
                    val knee = p[19] * 12f + 0.01f
                    val under = if (d <= -knee / 2f) 0f else if (d < knee / 2f) (d + knee / 2f) * (d + knee / 2f) / (2f * knee) else d
                    x *= Math.pow(10.0, maxOf(-80f, -under * (p[18] - 1f)) / 20.0).toFloat()
                }
                ring[wp] = x
                if (p[3] != 1f) {
                    ph += (1f - p[3]) / 960f
                    ph -= kotlin.math.floor(ph)
                    val s1 = kotlin.math.sin(3.14159f * ph)
                    val w = s1 * s1
                    x = tap(ph) * w + tap((ph + 0.5f) % 1f) * (1f - w)
                }
                wp = (wp + 1) and 4095
                if (p[1] > 0f) {
                    mp += 55f / SR
                    if (mp >= 1f) mp -= 1f
                    x += (x * kotlin.math.sin(6.28318f * mp) - x) * p[1]
                }
                for (b in 0..6) {
                    val k = b * 5
                    val y = c[k] * x + z1[b]
                    z1[b] = c[k + 1] * x - c[k + 3] * y + z2[b]
                    z2[b] = c[k + 2] * x - c[k + 4] * y
                    x = y
                }
                val crush = p[2]
                if (crush > 0f) x *= minOf(6000f / maxOf(env, 1f), 8f - 6.5f * ws)
                x *= minOf(p[0], 80f - 76f * ws)
                val card = x + (x - prev) * 0.8f * minOf(crush, 3f)
                prev = x
                var lim = kotlin.math.tanh(card / 32768f * (1f + crush * 3f) * p[4])
                if (crush > 0f) {
                    hp = 0.96f * (hp + lim - hpx)
                    hpx = lim
                    val sharp = hp + (hp - hpPrev) * minOf(crush, 3f)
                    hpPrev = hp
                    val hard = (sharp * (1f + crush * 3f)).coerceIn(-1f, 1f)
                    lim += (hard - lim) * minOf(crush, 1f)
                }
                lp1 += 0.32f * (lim - lp1)
                lp2 += 0.32f * (lp1 - lp2)
                lim += (lp2 - lim) * ws
                val echo = p.getOrElse(13) { 0f }
                if (echo > 0f) {
                    var wet = 0f
                    for (k in 0..3) {
                        val room = rooms[k]
                        val len = maxOf(1, (room.size * p[20] / 2f).toInt())
                        if (at[k] >= len) at[k] = 0
                        val old = room[at[k]]
                        wet += old
                        room[at[k]] = lim * 0.25f + old * p[21]
                        at[k] = (at[k] + 1) % len
                    }
                    lim = (lim + wet * echo * 10f).coerceIn(-1f, 1f)
                }
                lvl = maxOf(kotlin.math.abs(lim), lvl * 0.9995f)
                if (p.getOrElse(24) { 0f } > 0f) lim = lim * 0.65f + kotlin.math.tanh(acc[i] * gate / 32768f * 6f) * 0.35f
                var s = (lim * 32767).toInt() + (if (p.getOrElse(22) { 0f } > 0f) dry[i % 16384].toInt() else 0) + rnd.nextInt(7) - 3""")
sub(S, "acc[i] = m * mg", "if (fxp.getOrElse(22) { 0f } > 0f) { dry[i % 16384] = m * mg; acc[i] = 0f } else acc[i] = m * mg")
sub(S, "            val t = track ?: break", """            if (fxp.getOrElse(23) { 0f } > 0f) {
                if (mon == null) mon = runCatching {
                    val mb = android.media.AudioTrack.Builder()
                        .setAudioAttributes(android.media.AudioAttributes.Builder().setUsage(android.media.AudioAttributes.USAGE_MEDIA).build())
                        .setAudioFormat(android.media.AudioFormat.Builder().setSampleRate(SR)
                            .setEncoding(android.media.AudioFormat.ENCODING_PCM_16BIT)
                            .setChannelMask(android.media.AudioFormat.CHANNEL_OUT_STEREO).build())
                        .setBufferSizeInBytes(FRAME * 16)
                    android.media.AudioTrack.Builder::class.java.getMethod("setContext", android.content.Context::class.java).invoke(mb, ctx)
                    mb.build().also { it.play() }
                }.getOrNull()
                mon?.write(out, 0, n * 2, android.media.AudioTrack.WRITE_NON_BLOCKING)
            } else {
                mon?.release()
                mon = null
            }
            val t = track ?: break""")
sub("Engine.kt", "    fun setGains(", """    fun level(done: (Int) -> Unit) {
        io.execute { runCatching { if (binder != null) call(21, {}) { done(it.readInt()) } } }
    }

    fun setFx(p: FloatArray) {
        io.execute { runCatching { if (binder != null) call(20, { it.writeFloatArray(p) }) { it.readInt() } } }
    }

    fun setGains(""")
sub(M, "        // settings card", """        content.addView(eqCard(), lpMW(16))

        // settings card""")
sub(M, "            refreshLive()\n        }\n    }\n\n    private fun pollStatus", """            pushFx()
            refreshLive()
        }
    }

    private val redraw = ArrayList<() -> Unit>()

    private fun fx(key: String, def: Int) = getSharedPreferences("eq", MODE_PRIVATE).getInt(key, def)

    private fun setFx(key: String, v: Int) {
        getSharedPreferences("eq", MODE_PRIVATE).edit().putInt(key, v).apply()
        pushFx()
    }

    private fun pushFx() {
        val p = FloatArray(25)
                  p[23] = fx("hear", 0).toFloat()
                  p[24] = fx("clear", 0).toFloat()
                  p[22] = fx("songfx", 0).toFloat()
        p[13] = if (fx("revon", 0) == 1) fx("echo2", 0) / 100f else 0f
        p[14] = fx("gate", 0).toFloat()
        p[15] = fx("atk", 4) + 1f
        p[16] = fx("rel", 99) + 1f
        p[17] = fx("thr", 20) - 60f
        p[18] = fx("slope", 9) + 1f
        p[19] = fx("soft", 100) / 100f
        val room = fx("room2", 8)
        p[20] = floatArrayOf(1.2f, 1.8f, 0.3f, 1.7f, 0.8f, 0.9f, 1.3f, 0.5f, 1.6f, 2f, 0.4f)[room]
        p[21] = floatArrayOf(0.7f, 0.55f, 0.6f, 0.85f, 0.7f, 0.75f, 0.7f, 0.5f, 0.85f, 0.8f, 0.35f)[room]
        p[0] = fx("boost", 100) / 100f
        p[1] = fx("dark", 0) / 100f
        p[12] = fx("whistle", 0) / 100f
        p[2] = fx("crush", 0) / 100f
        p[3] = fx("pitch", 100) / 100f
        p[4] = Math.pow(10.0, (fx("level", 24) - 24) / 20.0).toFloat()
        for (b in 0..6) p[5 + b] = (fx("b" + b, 12) - 12).toFloat()
        for (b in 0..1) p[5 + b] += (fx("bass", 12) - 12).toFloat()
        for (b in 5..6) p[5 + b] += (fx("treble", 12) - 12).toFloat()
        if (fx("eqoff", 0) == 1) for (b in 0..6) p[5 + b] = 0f
        if (fx("bboost", 0) == 1) { p[5] += 8f; p[6] += 5f }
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
