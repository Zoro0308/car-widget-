package com.charger.widget

import android.content.Context

object SceneResolver {

    fun resolveLayerLayouts(context: Context): List<Int> {
        val phase = WidgetPrefs.resolveActivePhase(context)
        val speed = WidgetPrefs.getSpeed(context)
        val color = WidgetPrefs.getCarColor(context)
        val weather = WidgetPrefs.getWeather(context)

        // Single unified AnimatedVectorDrawable layer (sky + clouds + hills + roadside + road + lights + car)
        // Eliminates 6 redundant full-resolution ProgressBar surfaces & alpha-blend passes per frame on high-DPI tablets.
        val names = mutableListOf(
            "layer_full_${phase.key}_${color.key}_${speed.key}"
        )

        if (weather == WeatherMode.RAIN) {
            names.add("layer_weather_rain_${speed.key}")
        }

        return names.mapNotNull { name ->
            val resId = context.resources.getIdentifier(name, "layout", context.packageName)
            if (resId != 0) resId else null
        }
    }
}
