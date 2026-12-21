package com.charger.widget

import android.content.Context
import java.util.Calendar

enum class TimeMode(val key: String, val label: String) {
    AUTO("auto", "Auto (Sync)"),
    MORNING("morning", "Morning"),
    NOON("noon", "Noon"),
    SUNSET("sunset", "Sunset"),
    NIGHT("night", "Night");

    companion object {
        fun fromKey(key: String?): TimeMode = entries.firstOrNull { it.key == key } ?: AUTO
    }
}

enum class TimePhase(val key: String, val label: String) {
    MORNING("morning", "Morning"),
    NOON("noon", "Noon"),
    SUNSET("sunset", "Sunset"),
    NIGHT("night", "Night")
}

enum class CarColor(val key: String, val label: String, val swatchHex: String) {
    BLACK("black", "Dom's Black", "#1C2026"),
    RED("red", "Cherry Red", "#B81D24"),
    SILVER("silver", "Gunmetal", "#6E7785"),
    BLUE("blue", "Midnight Blue", "#1D4E89"),
    ORANGE("orange", "Hemi Orange", "#D95D1E");

    companion object {
        fun fromKey(key: String?): CarColor = entries.firstOrNull { it.key == key } ?: BLACK
    }
}

enum class DriveSpeed(val key: String, val label: String) {
    SLOW("slow", "Chill"),
    NORMAL("normal", "Normal"),
    FAST("fast", "Highway");

    companion object {
        fun fromKey(key: String?): DriveSpeed = entries.firstOrNull { it.key == key } ?: NORMAL
    }
}

enum class WeatherMode(val key: String, val label: String) {
    CLEAR("clear", "Clear"),
    RAIN("rain", "Rain");

    companion object {
        fun fromKey(key: String?): WeatherMode = entries.firstOrNull { it.key == key } ?: CLEAR
    }
}

enum class TapAction(val key: String, val label: String) {
    OPEN_STUDIO("studio", "Open Studio"),
    CYCLE_TIME("time", "Cycle Time"),
    TOGGLE_RAIN("rain", "Toggle Rain");

    companion object {
        fun fromKey(key: String?): TapAction = entries.firstOrNull { it.key == key } ?: OPEN_STUDIO
    }
}

object WidgetPrefs {
    private const val PREF_NAME = "charger_widget_prefs"
    private const val KEY_TIME_MODE = "time_mode"
    private const val KEY_CAR_COLOR = "car_color"
    private const val KEY_SPEED = "drive_speed"
    private const val KEY_WEATHER = "weather_mode"
    private const val KEY_TAP_ACTION = "tap_action"

    private fun prefs(context: Context) =
        context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)

    fun getTimeMode(context: Context): TimeMode =
        TimeMode.fromKey(prefs(context).getString(KEY_TIME_MODE, TimeMode.AUTO.key))

    fun setTimeMode(context: Context, mode: TimeMode) {
        prefs(context).edit().putString(KEY_TIME_MODE, mode.key).apply()
    }

    fun getCarColor(context: Context): CarColor =
        CarColor.fromKey(prefs(context).getString(KEY_CAR_COLOR, CarColor.BLACK.key))

    fun setCarColor(context: Context, color: CarColor) {
        prefs(context).edit().putString(KEY_CAR_COLOR, color.key).apply()
    }

    fun getSpeed(context: Context): DriveSpeed =
        DriveSpeed.fromKey(prefs(context).getString(KEY_SPEED, DriveSpeed.NORMAL.key))

    fun setSpeed(context: Context, speed: DriveSpeed) {
        prefs(context).edit().putString(KEY_SPEED, speed.key).apply()
    }

    fun getWeather(context: Context): WeatherMode =
        WeatherMode.fromKey(prefs(context).getString(KEY_WEATHER, WeatherMode.CLEAR.key))

    fun setWeather(context: Context, weather: WeatherMode) {
        prefs(context).edit().putString(KEY_WEATHER, weather.key).apply()
    }

    fun getTapAction(context: Context): TapAction =
        TapAction.fromKey(prefs(context).getString(KEY_TAP_ACTION, TapAction.OPEN_STUDIO.key))

    fun setTapAction(context: Context, action: TapAction) {
        prefs(context).edit().putString(KEY_TAP_ACTION, action.key).apply()
    }

    fun resolveActivePhase(context: Context): TimePhase {
        return when (getTimeMode(context)) {
            TimeMode.MORNING -> TimePhase.MORNING
            TimeMode.NOON -> TimePhase.NOON
            TimeMode.SUNSET -> TimePhase.SUNSET
            TimeMode.NIGHT -> TimePhase.NIGHT
            TimeMode.AUTO -> currentClockPhase()
        }
    }

    fun currentClockPhase(now: Calendar = Calendar.getInstance()): TimePhase {
        val minutes = now.get(Calendar.HOUR_OF_DAY) * 60 + now.get(Calendar.MINUTE)
        return when {
            minutes in 330 until 630 -> TimePhase.MORNING   // 05:30 - 10:29
            minutes in 630 until 990 -> TimePhase.NOON      // 10:30 - 16:29
            minutes in 990 until 1170 -> TimePhase.SUNSET   // 16:30 - 19:29
            else -> TimePhase.NIGHT                         // 19:30 - 05:29
        }
    }

    fun nextPhaseBoundaryMillis(now: Calendar = Calendar.getInstance()): Long {
        val boundaries = listOf(5 to 30, 10 to 30, 16 to 30, 19 to 30)
        val nowMillis = now.timeInMillis
        for ((h, m) in boundaries) {
            val candidate = (now.clone() as Calendar).apply {
                set(Calendar.HOUR_OF_DAY, h)
                set(Calendar.MINUTE, m)
                set(Calendar.SECOND, 5)
                set(Calendar.MILLISECOND, 0)
            }
            if (candidate.timeInMillis > nowMillis) {
                return candidate.timeInMillis
            }
        }
        return (now.clone() as Calendar).apply {
            add(Calendar.DAY_OF_YEAR, 1)
            set(Calendar.HOUR_OF_DAY, 5)
            set(Calendar.MINUTE, 30)
            set(Calendar.SECOND, 5)
            set(Calendar.MILLISECOND, 0)
        }.timeInMillis
    }
}
