package app.virtualmasterlink.companion;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Typeface;
import android.os.Bundle;
import android.view.Gravity;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

public class MainActivity extends Activity {
    private static final String VM_PACKAGE = "com.clone.android.dual.space";
    private TextView status;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setGravity(Gravity.CENTER_HORIZONTAL);
        root.setPadding(28, 48, 28, 28);
        root.setBackgroundColor(0xFF10141C);

        TextView title = new TextView(this);
        title.setText("VirtualMaster Link");
        title.setTextColor(0xFFFFFFFF);
        title.setTextSize(26);
        title.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        root.addView(title, params());

        TextView subtitle = new TextView(this);
        subtitle.setText("MCPE companion • Prototype 0.1.0");
        subtitle.setTextColor(0xFFB8C2D1);
        subtitle.setPadding(0, 10, 0, 30);
        root.addView(subtitle, params());

        status = new TextView(this);
        status.setTextColor(0xFFFFFFFF);
        status.setTextSize(16);
        status.setPadding(0, 8, 0, 24);
        root.addView(status, params());

        Button open = new Button(this);
        open.setText("Open Virtual Master");
        open.setOnClickListener(v -> openVm());
        root.addView(open, params());

        TextView help = new TextView(this);
        help.setText("1. Tap Open Virtual Master.\n2. Wait for its virtual Android system to start.\n3. Switch back to Minecraft using Recent apps.\n\nVirtual Master advertises background operation for apps inside its VM. Android does not let a Minecraft Bedrock add-on silently launch another app, so this companion uses a visible launch button.");
        help.setTextColor(0xFFD5DCE6);
        help.setTextSize(14);
        help.setPadding(0, 28, 0, 0);
        root.addView(help, params());
        setContentView(root);
        refreshStatus();
    }

    private LinearLayout.LayoutParams params() {
        return new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
    }

    private void refreshStatus() {
        try {
            getPackageManager().getPackageInfo(VM_PACKAGE, 0);
            status.setText("Status: Virtual Master is installed.");
        } catch (PackageManager.NameNotFoundException e) {
            status.setText("Status: Virtual Master not found. Install it, then reopen this app.");
        }
    }

    private void openVm() {
        Intent intent = getPackageManager().getLaunchIntentForPackage(VM_PACKAGE);
        if (intent == null) {
            status.setText("Could not open Virtual Master. Check that it is installed and enabled.");
            return;
        }
        try { startActivity(intent); }
        catch (Exception e) { status.setText("Android could not open Virtual Master: " + e.getMessage()); }
    }

    @Override protected void onResume() {
        super.onResume();
        if (status != null) refreshStatus();
    }
}
