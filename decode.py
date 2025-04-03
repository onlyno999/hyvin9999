import requests
import base64
import re

# 目标网页
URL = "https://alvin999.nbonlyno999.workers.dev/"

# 发送请求
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(URL, headers=headers)

if response.status_code == 200:
    print("✅ 网页获取成功")
    html_content = response.text

    # 提取 Hy2/Hy3/Hysteria 链接的 Base64 部分
    base64_matches = re.findall(r'[\w+/=]+', html_content)

    decoded_text = ""
    success_count = 0

    for i, base64_str in enumerate(base64_matches):
        try:
            # 只有长度是 4 的倍数的字符串才可能是有效 Base64
            if len(base64_str) % 4 == 0:
                decoded_bytes = base64.b64decode(base64_str)
                decoded_str = decoded_bytes.decode("utf-8", errors="ignore")
                
                # 过滤掉非代理协议的内容
                if any(proto in decoded_str.lower() for proto in ["http", "hy", "hysteria"]):
                    decoded_text += f"Decoded text {success_count+1}:\n{decoded_str}\n\n"
                    success_count += 1
                    print(f"✅ 成功解码第 {success_count} 个 Base64 内容")
        except Exception:
            pass  # 忽略解码失败的内容

    # 只有找到有效数据时才写入文件
    if success_count > 0:
        with open("decoded_output.txt", "w", encoding="utf-8") as f:
            f.write(decoded_text)
        print(f"🎉 解码完成，共解码 {success_count} 个 Base64 内容，已保存为 decoded_output.txt")
    else:
        print("❌ 没有有效的 Base64 数据解码")
else:
    print("❌ 无法访问目标网页")
