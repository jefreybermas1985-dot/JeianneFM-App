package com.jeiannefm.radio;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Intent;
import android.os.Build;
import android.os.IBinder;
import android.os.PowerManager;

public class AudioKeepAliveService extends Service {
    private static final String CH = "jeianne_fm_playback";
    private PowerManager.WakeLock wl;

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        NotificationManager nm = (NotificationManager) getSystemService("notification");
        if (Build.VERSION.SDK_INT >= 26) {
            nm.createNotificationChannel(new NotificationChannel(CH, "Jeianne FM", 2));
        }
        Intent open = new Intent(this, MainActivity.class).setFlags(0x20000000);
        PendingIntent pi = PendingIntent.getActivity(this, 0, open, 0x0c000000);
        Notification.Builder b = Build.VERSION.SDK_INT >= 26
                ? new Notification.Builder(this, CH)
                : new Notification.Builder(this);
        Notification n = b.setContentTitle("Jeianne FM")
                .setContentText("Naka-tune in ang radyo")
                .setSmallIcon(getApplicationInfo().icon)
                .setContentIntent(pi)
                .setOngoing(true)
                .build();
        if (Build.VERSION.SDK_INT >= 29) {
            startForeground(2, n, 2);
        } else {
            startForeground(2, n);
        }
        if (wl == null) {
            PowerManager pm = (PowerManager) getSystemService("power");
            wl = pm.newWakeLock(1, "JeianneFM:audio");
            wl.acquire();
        }
        return 1;
    }

    @Override
    public void onTaskRemoved(Intent rootIntent) {
        stopSelf();
    }

    @Override
    public void onDestroy() {
        if (wl != null && wl.isHeld()) {
            wl.release();
        }
        super.onDestroy();
    }
}
