package com.charger.widget

import android.content.Context

object SceneResolver {

    fun resolveLayerLayouts(context: Context): List<Int> {
        val phase = WidgetPrefs.resolveActivePhase(context)
        val speed = WidgetPrefs.getSpeed(context)
        val color = WidgetPrefs.getCarColor(context)
        val weather = WidgetPrefs.getWeather(context)

        val names = mutableListOf(
            "layer_sky_${phase.key}",
            "layer_clouds_${phase.key}_${speed.key}",
            "layer_hills_${phase.key}_${speed.key}",
            "layer_roadside_${phase.key}_${speed.key}",
            "layer_road_${phase.key}_${speed.key}",
            "layer_lights_${phase.key}",
            "layer_car_${color.key}_${speed.key}"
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
