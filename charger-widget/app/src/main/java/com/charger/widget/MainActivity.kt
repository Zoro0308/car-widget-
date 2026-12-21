package com.charger.widget

import android.app.Activity
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.widget.Button
import android.widget.FrameLayout
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {

    private lateinit var previewBgContainer: FrameLayout
    private lateinit var previewSceneRoot: FrameLayout
    private lateinit var statusSubtitle: TextView
    private lateinit var btnPreviewBg: Button

    private var previewBgIndex = 0
    private val previewBgs = listOf(
        Color.parseColor("#0B0F1A") to "Midnight Wallpaper",
        Color.parseColor("#1D334F") to "Twilight Blue",
        Color.parseColor("#2A2238") to "Dusk Violet",
        Color.parseColor("#DCE6F2") to "Light Wallpaper"
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        previewBgContainer = findViewById(R.id.preview_bg_container)
        previewSceneRoot = findViewById(R.id.preview_scene_root)
        statusSubtitle = findViewById(R.id.txt_status_subtitle)
        btnPreviewBg = findViewById(R.id.btn_preview_bg)

        btnPreviewBg.setOnClickListener {
            previewBgIndex = (previewBgIndex + 1) % previewBgs.size
            applyPreviewBackground()
        }

        applyPreviewBackground()
        renderControls()
        refreshSceneAndWidget(pushWidget = true)
    }

    private fun applyPreviewBackground() {
        val (color, label) = previewBgs[previewBgIndex]
        val bg = GradientDrawable().apply {
            setColor(color)
            cornerRadius = dp(18).toFloat()
            setStroke(dp(1), Color.parseColor("#2D3748"))
        }
        previewBgContainer.background = bg
        btnPreviewBg.text = "Test BG: $label"
    }

    private fun renderControls() {
        buildChipRow(
            containerId = R.id.row_time_mode,
            items = TimeMode.entries.map { it.label to (it == WidgetPrefs.getTimeMode(this)) },
            onSelect = { index ->
                WidgetPrefs.setTimeMode(this, TimeMode.entries[index])
                renderControls()
                refreshSceneAndWidget(pushWidget = true)
            }
        )

        buildChipRow(
            containerId = R.id.row_car_color,
            items = CarColor.entries.map { it.label to (it == WidgetPrefs.getCarColor(this)) },
            swatchColors = CarColor.entries.map { Color.parseColor(it.swatchHex) },
            onSelect = { index ->
                WidgetPrefs.setCarColor(this, CarColor.entries[index])
                renderControls()
                refreshSceneAndWidget(pushWidget = true)
            }
        )

        buildChipRow(
            containerId = R.id.row_speed,
            items = DriveSpeed.entries.map { it.label to (it == WidgetPrefs.getSpeed(this)) },
            onSelect = { index ->
                WidgetPrefs.setSpeed(this, DriveSpeed.entries[index])
                renderControls()
                refreshSceneAndWidget(pushWidget = true)
            }
        )

        buildChipRow(
            containerId = R.id.row_weather,
            items = WeatherMode.entries.map { it.label to (it == WidgetPrefs.getWeather(this)) },
            onSelect = { index ->
                WidgetPrefs.setWeather(this, WeatherMode.entries[index])
                renderControls()
                refreshSceneAndWidget(pushWidget = true)
            }
        )

        buildChipRow(
            containerId = R.id.row_tap_action,
            items = TapAction.entries.map { it.label to (it == WidgetPrefs.getTapAction(this)) },
            onSelect = { index ->
                WidgetPrefs.setTapAction(this, TapAction.entries[index])
                renderControls()
                refreshSceneAndWidget(pushWidget = true)
            }
        )
    }

    private fun buildChipRow(
        containerId: Int,
        items: List<Pair<String, Boolean>>,
        swatchColors: List<Int>? = null,
        onSelect: (Int) -> Unit
    ) {
        val row = findViewById<LinearLayout>(containerId)
        row.removeAllViews()

        items.forEachIndexed { index, (label, isSelected) ->
            val chip = TextView(this).apply {
                text = label
                textSize = 13f
                setTextColor(if (isSelected) Color.WHITE else Color.parseColor("#B0BAC9"))
                setPadding(dp(14), dp(9), dp(14), dp(9))

                val bg = GradientDrawable().apply {
                    cornerRadius = dp(20).toFloat()
                    if (isSelected) {
                        setColor(swatchColors?.getOrNull(index) ?: Color.parseColor("#E63946"))
                        setStroke(dp(2), Color.parseColor("#FFFFFF"))
                    } else {
                        setColor(Color.parseColor("#18202C"))
                        setStroke(dp(1), swatchColors?.getOrNull(index) ?: Color.parseColor("#2D3748"))
                    }
                }
                background = bg

                val params = LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.WRAP_CONTENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT
                ).apply {
                    marginEnd = dp(8)
                }
                layoutParams = params
                setOnClickListener { onSelect(index) }
            }
            row.addView(chip)
        }
    }

    private fun refreshSceneAndWidget(pushWidget: Boolean) {
        previewSceneRoot.removeAllViews()
        val inflater = LayoutInflater.from(this)
        val layouts = SceneResolver.resolveLayerLayouts(this)
        for (layoutRes in layouts) {
            inflater.inflate(layoutRes, previewSceneRoot, true)
        }

        val mode = WidgetPrefs.getTimeMode(this)
        val activePhase = WidgetPrefs.resolveActivePhase(this)
        val color = WidgetPrefs.getCarColor(this)
        val speed = WidgetPrefs.getSpeed(this)
        val weather = WidgetPrefs.getWeather(this)

        val timeText = if (mode == TimeMode.AUTO) {
            "Auto (${activePhase.label})"
        } else {
            activePhase.label
        }
        statusSubtitle.text = "$timeText  •  ${color.label}  •  ${speed.label}  •  ${weather.label}"

        if (pushWidget) {
            ChargerWidgetProvider.updateAllWidgets(this)
        }
    }

    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()
}
