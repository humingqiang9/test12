import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

/// 异步函数：获取网络数据并保存到随机命名的.dart文件中
/// 注意：需要在项目中添加 `http: ^1.1.0` 依赖。运行 `dart pub get` 获取依赖。
Future<void> fetchAndSaveData() async {
  const String url = 'https://jsonplaceholder.typicode.com/posts/1';

  try {
    print('正在从 $url 获取数据...');
    final response = await http.get(Uri.parse(url));

    if (response.statusCode == 200) {
      final data = jsonDecode(response.body);
      print('数据获取成功: ${data['title']}');

      // 生成随机文件名
      final randomFileName = 'data_output_${DateTime.now().millisecondsSinceEpoch}.dart';

      // 将数据转换为 Dart 代码字符串
      final fileContent = '''
// 此文件由 fetchAndSaveData() 函数自动生成
// 生成时间: ${DateTime.now().toIso8601String()}

/// 从网络获取的数据
const Map<String, dynamic> networkData = $data;

void main() {
  print('从网络获取的数据 ID: \${networkData['id']}');
  print('标题: \${networkData['title']}');
  print('内容: \${networkData['body']}');
}
''';

      // 写入文件
      final file = File(randomFileName);
      await file.writeAsString(fileContent);

      print('数据已保存到文件: $randomFileName');
    } else {
      print('请求失败，状态码: ${response.statusCode}');
    }
  } catch (e) {
    print('发生错误: $e');
  }
}

void main() async {
  await fetchAndSaveData();
}