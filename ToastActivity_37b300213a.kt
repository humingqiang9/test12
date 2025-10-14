package com.example.toastactivity

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val toastMessage = "Hello from Kotlin!"
        Toast.makeText(this, toastMessage, Toast.LENGTH_SHORT).show()
    }
}
