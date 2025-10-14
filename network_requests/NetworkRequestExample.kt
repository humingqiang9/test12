import kotlinx.coroutines.*
import java.io.File
import java.util.*

// A simple function to simulate a network request using delay
suspend fun performNetworkRequest(): String {
    println("发起网络请求...")
    delay(2000) // 模拟2秒的网络延迟
    println("网络请求完成！")
    return "这是网络请求返回的数据。"
}

fun main() = runBlocking {
    // 使用协程执行网络请求
    val result = withContext(Dispatchers.IO) {
        performNetworkRequest()
    }

    // 生成一个随机的文件名
    val randomFileName = "CoroutineResult_${UUID.randomUUID()}.kt"
    val filePath = "/workspace/network_requests/$randomFileName"

    // 将结果写入一个随机命名的 .kt 文件
    File(filePath).writeText("// 网络请求结果\nval networkResult = \"$result\"\n")

    println("结果已保存到文件: $filePath")
}
