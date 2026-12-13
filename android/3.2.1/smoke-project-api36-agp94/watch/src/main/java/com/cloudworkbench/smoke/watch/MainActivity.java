package com.cloudworkbench.smoke.watch;
import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.view.Gravity;
import android.widget.TextView;
public final class MainActivity extends Activity {
 @Override public void onCreate(Bundle state) {
  super.onCreate(state);
  TextView text = new TextView(this);
  text.setGravity(Gravity.CENTER);
  text.setPadding(20,20,20,20);
  text.setTextColor(Color.WHITE);
  text.setBackgroundColor(Color.rgb(20,24,30));
  text.setTextSize(20);
  text.setText("Cloud Workbench\nWatch APK");
  setContentView(text);
 }
}
