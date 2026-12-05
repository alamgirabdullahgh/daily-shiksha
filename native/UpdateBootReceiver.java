package com.dailyshiksha.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

// ফোন চালু বা অ্যাপ আপডেট হলে আপডেট-পাহারা আবার বসায় (রুকিয়ার AlarmBootReceiver-এর আপডেট-অংশ)
public class UpdateBootReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context c, Intent i) {
        if (Intent.ACTION_MY_PACKAGE_REPLACED.equals(i.getAction())) BgUpdater.afterUpdate(c);
        BgUpdater.schedule(c);
    }
}
