p5 = "app/src/main/kotlin/com/mememic/app/MainActivity.kt"
s = open(p5, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

def cut(a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]

# الثيم الافتراضي وردي غامق
assert 'fx("theme", 5)' in s
s = s.replace('fx("theme", 5)', 'fx("theme", 4)')

# Effects تطلع أول شي تحت الصورة
top = cut('row("ضخم" to', 'fun section(name: String)')
rep(top, "")
rep('section("الأصوات والطمر")', top + 'section("الأصوات والطمر")')

# قسم Effects غامق
rep('val rev = box(Color.WHITE)', 'val rev = box(Color.TRANSPARENT)\n        rev.tag = null')
rep('Color.rgb(215, 215, 215)', 'Color.argb(30, 255, 255, 255)')
rep('list.setBackgroundColor(Color.WHITE)', 'list.setBackgroundColor(Color.rgb(22, 22, 22))')
rep('if (n == now) Color.BLACK else Color.WHITE', 'if (n == now) Color.rgb(90, 90, 90) else Color.rgb(22, 22, 22)')
rep('if (n == now) Color.WHITE else Color.BLACK', 'Color.WHITE')

# حالة المايك
hear = 'toggle(rev, "أسمع صوتي (حط سماعة)", "hear")'
rep(hear, hear + """
        val state = Ui.label(this, "المايك: ينتظر", 13f, Color.WHITE, true)
        rev.addView(state)
        state.postDelayed(object : Runnable {
            override fun run() {
                Engine.level { v -> state.post { state.text = if (v > 1) "المايك: شغال" else "المايك: ينتظر" } }
                if (panel === root) state.postDelayed(this, 300)
            }
        }, 300)""")

# خانة اسم الأغنية
old = cut('row("شغل" to', 'row("تحديث القائمة"')
rep(old, """val songRow = LinearLayout(this)
        val query = android.widget.EditText(this)
        query.hint = "اسم الأغنية"
        query.textSize = 13f
        query.setSingleLine()
        fun keyboard(on: Boolean) {
            lp.flags = if (on) android.view.WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL
                else android.view.WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE
            wm.updateViewLayout(root, lp)
        }
        query.setOnTouchListener { _, e ->
            if (e.action == android.view.MotionEvent.ACTION_DOWN) keyboard(true)
            false
        }
        songRow.addView(query, LinearLayout.LayoutParams(0, -2, 2f))
        fun add(name: String, onTap: () -> Unit) =
            songRow.addView(key(name, onTap), LinearLayout.LayoutParams(0, -2, 1f).apply { marginStart = dp(4) })
        add("شغل") {
            keyboard(false)
            val all = SoundStore.list(this)
            val q = query.text.toString().trim()
            val x = if (q.isEmpty()) all.firstOrNull { it.name == last } ?: all.firstOrNull()
                else all.firstOrNull { it.name.contains(q, true) }
            if (x != null) play(x) else toast("ما لقيت الأغنية")
        }
        add("ملف") { keyboard(false); importFiles() }
        add("وقف") { keyboard(false); Engine.stopSounds() }
        col.addView(songRow, lpMW(6))
        """)
open(p5, "w", encoding="utf-8").write(s)
