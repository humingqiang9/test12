package com.example.randomactivity

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

class RandomActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main) // Assuming a basic layout

        // Display a toast message
        Toast.makeText(this, "Hello from RandomActivity!", Toast.LENGTH_SHORT).show()
    }
}