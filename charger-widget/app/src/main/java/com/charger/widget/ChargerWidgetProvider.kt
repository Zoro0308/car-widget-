package com.charger.widget

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews

class ChargerWidgetProvider : AppWidgetProvider() {

    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray
    ) {
        for (appWidgetId in appWidgetIds) {
            updateSingleWidget(context, appWidgetManager, appWidgetId)
        }
        scheduleNextPhaseSync(context)
    }

    override fun onEnabled(context: Context) {
        super.onEnabled(context)
        scheduleNextPhaseSync(context)
    }

    override fun onDisabled(context: Context) {
        super.onDisabled(context)
        cancelPhaseSync(context)
    }

    override fun onReceive(context: Context, intent: Intent) {
        super.onReceive(context, intent)
        when (intent.action) {
            ACTION_PHASE_SYNC,
            Intent.ACTION_TIME_CHANGED,
            Intent.ACTION_TIMEZONE_CHANGED,
            Intent.ACTION_BOOT_COMPLETED -> {
                updateAllWidgets(context)
                scheduleNextPhaseSync(context)
            }
            ACTION_WIDGET_TAP -> {
                handleWidgetTap(context)
            }
        }
    }

    private fun handleWidgetTap(context: Context) {
        when (WidgetPrefs.getTapAction(context)) {
            TapAction.OPEN_STUDIO -> {
                val launch = Intent(context, MainActivity::class.java).apply {
                    flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
                }
                context.startActivity(launch)
            }
            TapAction.CYCLE_TIME -> {
                val modes = TimeMode.entries
                val currentIdx = modes.indexOf(WidgetPrefs.getTimeMode(context))
                val nextMode = modes[(currentIdx + 1) % modes.size]
                WidgetPrefs.setTimeMode(context, nextMode)
                updateAllWidgets(context)
            }
            TapAction.TOGGLE_RAIN -> {
                val nextWeather = if (WidgetPrefs.getWeather(context) == WeatherMode.CLEAR) {
                    WeatherMode.RAIN
                } else {
                    WeatherMode.CLEAR
                }
                WidgetPrefs.setWeather(context, nextWeather)
                updateAllWidgets(context)
            }
        }
    }

    companion object {
        const val ACTION_PHASE_SYNC = "com.charger.widget.ACTION_PHASE_SYNC"
        const val ACTION_WIDGET_TAP = "com.charger.widget.ACTION_WIDGET_TAP"

        fun updateAllWidgets(context: Context) {
            val manager = AppWidgetManager.getInstance(context)
            val ids = manager.getAppWidgetIds(
                ComponentName(context, ChargerWidgetProvider::class.java)
            )
            for (id in ids) {
                updateSingleWidget(context, manager, id)
            }
            if (ids.isNotEmpty()) {
                scheduleNextPhaseSync(context)
            }
        }

        private fun updateSingleWidget(
            context: Context,
            manager: AppWidgetManager,
            appWidgetId: Int
        ) {
            val root = RemoteViews(context.packageName, R.layout.widget_charger)
            root.removeAllViews(R.id.scene_root)

            val layerLayouts = SceneResolver.resolveLayerLayouts(context)
            for (layoutRes in layerLayouts) {
                root.addView(R.id.scene_root, RemoteViews(context.packageName, layoutRes))
            }

            val tapIntent = Intent(context, ChargerWidgetProvider::class.java).apply {
                action = ACTION_WIDGET_TAP
            }
            val tapPendingIntent = PendingIntent.getBroadcast(
                context,
                1001,
                tapIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            root.setOnClickPendingIntent(R.id.scene_root, tapPendingIntent)

            manager.updateAppWidget(appWidgetId, root)
        }

        fun scheduleNextPhaseSync(context: Context) {
            val alarmManager = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            val syncIntent = Intent(context, ChargerWidgetProvider::class.java).apply {
                action = ACTION_PHASE_SYNC
            }
            val pendingIntent = PendingIntent.getBroadcast(
                context,
                2002,
                syncIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            val triggerAt = WidgetPrefs.nextPhaseBoundaryMillis()
            alarmManager.setAndAllowWhileIdle(AlarmManager.RTC, triggerAt, pendingIntent)
        }

        private fun cancelPhaseSync(context: Context) {
            val alarmManager = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            val syncIntent = Intent(context, ChargerWidgetProvider::class.java).apply {
                action = ACTION_PHASE_SYNC
            }
            val pendingIntent = PendingIntent.getBroadcast(
                context,
                2002,
                syncIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            alarmManager.cancel(pendingIntent)
        }
    }
}
