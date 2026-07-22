package com.blackkat.core;

import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
import org.json.JSONObject;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Scanner;

public class MainActivity extends AppCompatActivity {

    private EditText inputCode, inputPayload;
    private TextView outputConsole;
    private Button btnSend;

    // Adres IP komputera w lokalnej sieci Wi-Fi (podmień na IP swojego PC, np. 192.168.1.50)
    private static final String SERVER_URL = "http://192.168.1.100:5000/api/command";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        inputCode = findViewById(R.id.inputCode);
        inputPayload = findViewById(R.id.inputPayload);
        outputConsole = findViewById(R.id.outputConsole);
        btnSend = findViewById(R.id.btnSend);

        inputCode.setText("2921"); // Domyślny tajny kod admina

        btnSend.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                String code = inputCode.getText().toString();
                String payload = inputPayload.getText().toString();
                sendSecureCommand(code, "self_evolve", payload);
            }
        });
    }

    private void sendSecureCommand(final String code, final String action, final String payload) {
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    URL url = new URL(SERVER_URL);
                    HttpURLConnection conn = (HttpURLConnection) url.openConnection();
                    conn.setRequestMethod("POST");
                    conn.setRequestProperty("Content-Type", "application/json; charset=UTF-8");
                    conn.setDoOutput(true);

                    JSONObject jsonParam = new JSONObject();
                    jsonParam.put("code", code);
                    jsonParam.put("action", action);
                    jsonParam.put("payload", payload);

                    OutputStream os = conn.getOutputStream();
                    os.write(jsonParam.toString().getBytes("UTF-8"));
                    os.flush();
                    os.close();

                    Scanner scanner = new Scanner(conn.getInputStream());
                    StringBuilder response = new StringBuilder();
                    while (scanner.hasNext()) {
                        response.append(scanner.nextLine());
                    }
                    scanner.close();

                    final JSONObject jsonResponse = new JSONObject(response.toString());
                    final String outputText = jsonResponse.getString("output");

                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            outputConsole.append("\\n[ANDROID_NODE]: " + outputText);
                        }
                    });

                } catch (Exception e) {
                    final String err = e.getMessage();
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            outputConsole.append("\\n[BŁĄD POŁĄCZENIA]: " + err);
                        }
                    });
                }
            }
        }).start();
    }
}