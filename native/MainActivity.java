package com.dailyshiksha.app;

import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.view.WindowInsetsController;
import android.webkit.WebView;

import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(UpdaterPlugin.class);
        super.onCreate(savedInstanceState);
        try {
            // দুই আঙুলে চিমটি কেটে লেখা বড়/ছোট
            android.webkit.WebSettings ws = getBridge().getWebView().getSettings();
            ws.setSupportZoom(true);
            ws.setBuiltInZoomControls(true);
            ws.setDisplayZoomControls(false);
        } catch (Exception ignored) {}
        // ফোনের ব্যাক বাটন: আগে অ্যাপের ভেতরে ধাপে ধাপে ফেরে (JS __drBackKey), হোমে থাকলে তবেই অ্যাপ বন্ধ
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override public void handleOnBackPressed() {
                try {
                    getBridge().getWebView().evaluateJavascript(
                        "(function(){try{return window.__drBackKey?window.__drBackKey():false}catch(e){return false}})()",
                        v -> { if (!"true".equals(v)) finish(); });
                } catch (Exception e) { finish(); }
            }
        });
        applyStatusBar();
        // আপডেটের নোটিফিকেশন দেখাতে Android ১৩+ এ অনুমতি লাগে
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED)
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 4411);
        BgUpdater.schedule(this, 60 * 1000L); // অ্যাপ খোলার ১ মিনিট পর থেকে ব্যাকগ্রাউন্ড আপডেট-পাহারা চালু
    }

    @Override
    public void onPause() {
        BgUpdater.fg = false;
        super.onPause();
    }

    // স্ট্যাটাস বার (সময়/নেটওয়ার্ক/ব্যাটারি): হেডারের ব্যাকগ্রাউন্ডের একই রং (দিনে #fffdf7, ডার্ক মোডে #121e28); আইকন রংও সেই অনুযায়ী
    private void applyStatusBar() {
        try {
            boolean night = (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
            Window w = getWindow();
            w.setStatusBarColor(Color.parseColor(night ? "#121e28" : "#fffdf7"));
            if (Build.VERSION.SDK_INT >= 30) {
                WindowInsetsController c = w.getInsetsController();
                if (c != null) c.setSystemBarsAppearance(night ? 0 : WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS, WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS);
            } else if (Build.VERSION.SDK_INT >= 23) {
                View d = w.getDecorView();
                int f = d.getSystemUiVisibility();
                d.setSystemUiVisibility(night ? (f & ~View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR) : (f | View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR));
            }
        } catch (Exception ignored) {}
    }

    @Override
    public void onConfigurationChanged(Configuration newConfig) {
        super.onConfigurationChanged(newConfig);
        applyStatusBar();
    }

    @Override
    public void onResume() {
        super.onResume();
        BgUpdater.fg = true;
        BgUpdater.clearNotice(this);
    }
}
