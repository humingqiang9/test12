import kotlinx.coroutines.*
import io.ktor.client.*
import io.ktor.client.engine.cio.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import java.io.File
import kotlin.io.path.createTempFile

fun main() = runBlocking {
    val client = HttpClient(CIO)

    try {
        val response: HttpResponse = client.get("https://httpbin.org/get")
        val responseBody = response.bodyAsText()
        println("Response Status: ${response.status}")
        println("Response Body: $responseBody")

        // 生成随机文件名并保存响应
        val tempFile = createTempFile(suffix = ".kt").toFile()
        tempFile.writeText("// Network Request Result\n\n$responseBody")
        println("Response saved to: ${tempFile.absolutePath}")

    } catch (e: Exception) {
        println("An error occurred: ${e.message}")
    } finally {
        client.close()
    }
}