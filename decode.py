import requests
import re
import base64

# 目标网页
URL = "https://alvin999.nbonlyno999.workers.dev/"

# 发送请求
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(URL, headers=headers)

if response.status_code == 200:
    print("网页获取成功")
    html_content = response.text

    # 查找 Base64 编码的内容
    base64_matches = re.findall(r'data:.*?;base64,([\w+/=]+)', html_content)

    if not base64_matches:
        print("没有找到 Base64 编码的内容")
    else:
        print(f"找到 {len(base64_matches)} 个 Base64 编码")

    decoded_text = ""
    for i, base64_str in enumerate(base64_matches):
        try:
            decoded_bytes = base64.b64decode(base64_str)
            decoded_str = decoded_bytes.decode("utf-8", errors="ignore")
            decoded_text += f"Decoded text {i+1}:\n{decoded_str}\n\n"
            print(f"解码成功，第{i+1}个 Base64 内容")
        except Exception as e:
            print(f"Base64 解码失败: {e}")

    # 如果有解码内容，则保存
    if decoded_text:
        with open("decoded_output.txt", "w", encoding="utf-8") as f:
            f.write(decoded_text)
        print("解码完成，文件已保存为 decoded_output.txt")
    else:
        print("没有解码内容，未生成文件")
else:
    print("无法访问目标网页")
