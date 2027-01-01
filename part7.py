p7 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p7, encoding="utf-8").read()
a = "root.addView(bar4)"
assert s.count(a) == 1, a

new = """fun frame() = android.graphics.drawable.GradientDrawable().apply {
            setColor(Color.TRANSPARENT)
            setStroke(dp(1), Color.argb(70, 128, 128, 128))
            cornerRadius = dpf(10)
        }
        fun card() = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = frame()
            setPadding(dp(8), dp(8), dp(8), dp(8))
            clipChildren = false
        }
        fun cardLp() = LinearLayout.LayoutParams(-1, -2).apply { setMargins(dp(8), dp(5), dp(8), dp(5)) }

        // أسمع صوتي + حالة المايك بسطر واحد
        val at = rev.indexOfChild(state)
        if (at > 0) {
            val check = rev.getChildAt(at - 1)
            rev.removeView(state)
            rev.removeView(check)
            val line = LinearLayout(this)
            line.layoutDirection = View.LAYOUT_DIRECTION_LTR
            line.gravity = Gravity.CENTER_VERTICAL
            line.addView(check, LinearLayout.LayoutParams(0, -2, 1f))
            line.addView(state, LinearLayout.LayoutParams(-2, -2).apply { marginStart = dp(8) })
            rev.addView(line, at - 1, lpMW(6))
        }

        // إطار واضح للبيئات والقائمة
        group.background = frame()
        group.setPadding(dp(8), dp(8), dp(8), dp(8))
        (list.parent as? View)?.let {
            it.background = frame()
            it.setPadding(dp(2), dp(2), dp(2), dp(2))
        }

        // الثيم والمضخم بصف واحد
        val theme = (0 until col.childCount).map { col.getChildAt(it) }
            .firstOrNull { it is TextView && it.text.contains("⇕") }
        if (theme != null) {
            val i = col.indexOfChild(theme)
            val amp = col.getChildAt(i + 1)
            if (amp != null) {
                col.removeView(theme)
                col.removeView(amp)
                val line = LinearLayout(this)
                line.layoutDirection = View.LAYOUT_DIRECTION_LTR
                line.gravity = Gravity.CENTER_VERTICAL
                line.addView(theme, LinearLayout.LayoutParams(-2, dp(38)).apply { marginEnd = dp(8) })
                line.addView(amp, LinearLayout.LayoutParams(0, -2, 1f))
                col.addView(line, i, lpMW(6))
            }
        }

        // تقسيم البانل لكروت: المؤثرات، المشغل، التحكم
        val kids = (0 until col.childCount).map { col.getChildAt(it) }
        col.removeAllViews()
        var box = card()
        fun flush() {
            if (box.childCount > 0) col.addView(box, cardLp())
            box = card()
        }
        for (v in kids) {
            if (v === rev) {
                flush()
                rev.background = frame()
                col.addView(rev, cardLp())
            } else {
                box.addView(v, v.layoutParams ?: lpMW(6))
                if (v === songs) flush()
            }
        }
        flush()

        // شريط سفلي متماسك
        val dock = card()
        dock.setPadding(0, 0, 0, 0)
        root.removeView(sections)
        dock.addView(sections)
        dock.addView(bar4)
        root.addView(dock, cardLp())"""

s = s.replace(a, new)
open(p7, "w", encoding="utf-8").write(s)
