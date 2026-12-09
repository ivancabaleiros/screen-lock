package com.tellmeaproblem.screenlock;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.Process;
import android.provider.Settings;
import android.text.TextUtils;
import android.widget.Button;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends Activity {

    private static final int MAX_TRIES = 20;

    private final Handler handler = new Handler(Looper.getMainLooper());
    private TextView status;
    private boolean locking;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        status = findViewById(R.id.text_status);
        Button btn = findViewById(R.id.btn_lock);
        btn.setOnClickListener(new android.view.View.OnClickListener() {
            @Override
            public void onClick(android.view.View v) {
                openAccessibilitySettings();
            }
        });
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (isServiceEnabled(this)) {
            status.setText(R.string.status_on);
            locking = false;
            attemptLock(MAX_TRIES);
        } else {
            status.setText(R.string.status_off);
        }
    }

    private void attemptLock(final int tries) {
        if (locking) {
            return;
        }
        if (LockAccessibilityService.lockScreen()) {
            locking = true;
            status.setText(R.string.status_on);
            finishAndRemoveTask();
            handler.postDelayed(new Runnable() {
                @Override
                public void run() {
                    Process.killProcess(Process.myPid());
                }
            }, 900);
            return;
        }
        if (!isServiceEnabled(this)) {
            status.setText(R.string.status_off);
            return;
        }
        if (tries <= 0) {
            Toast.makeText(this, R.string.not_ready, Toast.LENGTH_SHORT).show();
            return;
        }
        handler.postDelayed(new Runnable() {
            @Override
            public void run() {
                attemptLock(tries - 1);
            }
        }, 200);
    }

    private void openAccessibilitySettings() {
        Toast.makeText(this, R.string.manual, Toast.LENGTH_LONG).show();
        startActivity(new Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS));
    }

    private static boolean isServiceEnabled(Context ctx) {
        String enabled = Settings.Secure.getString(
                ctx.getContentResolver(), Settings.Secure.ENABLED_ACCESSIBILITY_SERVICES);
        if (enabled == null) {
            return false;
        }
        ComponentName target = new ComponentName(ctx, LockAccessibilityService.class);
        TextUtils.SimpleStringSplitter splitter = new TextUtils.SimpleStringSplitter(':');
        splitter.setString(enabled);
        while (splitter.hasNext()) {
            String entry = splitter.next();
            if (entry == null || entry.isEmpty()) {
                continue;
            }
            if (entry.equalsIgnoreCase(target.flattenToString())) {
                return true;
            }
            ComponentName parsed = ComponentName.unflattenFromString(entry);
            if (target.equals(parsed)) {
                return true;
            }
        }
        return false;
    }
}
