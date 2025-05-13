import requests
import base64
import re

# 目标网页列表（可以添加多个）
URLS = [
    "https://alvin999.nbonlyno999.workers.dev",
    "https://gob64.topmarco.tech",
    "https://proxypool.link/vmess/sub",
    "https://raw.githubusercontent.com/shaoyouvip/free/refs/heads/main/base64.txt",
    "https://gitlab.com/api/v4/projects/67260964/repository/files/yyyy02We%2FqQRLivILf/raw?ref=main&private",
    "https://gy.lzjjjjjjj.pp.ua/sub?token=lzj666",
    "https://gy.xiaozi.us.kg/sub?token=lzj666",
    "https://raw.githubusercontent.com/cipherorcom/free-nodes/refs/heads/main/base64.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub1.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub2.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub3.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub4.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub5.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub6.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub7.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub8.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub9.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub10.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub11.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub12.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub13.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub14.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub15.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub16.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub17.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub18.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub19.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub20.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub21.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub22.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub23.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub24.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub25.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub26.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub27.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub28.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub29.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub30.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub31.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub32txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub33.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub34.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub35.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub36.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub37.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub38.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub39.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub1.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub2.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub3.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub4.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub5.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub6.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub7.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub8.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub9.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Sub10.txt",


]

# 代理协议关键词（支持 vmess, trojan, hysteria2, vless, ss, hy）
PROTOCOLS = ["vmess://", "trojan://", "hysteria2://", "vless://", "ss://", "hy://"]

# 请求头，模拟正常浏览器访问
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 存储去重后的代理信息
proxy_set = set()

for url in URLS:
    try:
        print(f"🔍 正在访问: {url}")
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            print(f"✅ {url} 网页获取成功")

            # 获取网页内容
            html_content = response.text

            # **1️⃣ 直接提取明文代理地址**
            proxy_matches = re.findall(r'(vmess://[^\s]+|trojan://[^\s]+|hysteria2://[^\s]+|vless://[^\s]+|ss://[^\s]+|hy://[^\s]+)', html_content)

            for proxy in proxy_matches:
                proxy_set.add(proxy)
                print(f"✅ 发现明文代理地址：{proxy}")

            # **2️⃣ 提取 Base64 片段**
            base64_matches = re.findall(r'[\w+/=]+', html_content)

            for base64_str in base64_matches:
                try:
                    # 只有长度是 4 的倍数的字符串才可能是有效 Base64
                    if len(base64_str) % 4 == 0:
                        decoded_bytes = base64.b64decode(base64_str)
                        decoded_str = decoded_bytes.decode("utf-8", errors="ignore")

                        # 只保留可能是代理链接的内容
                        if any(proto in decoded_str.lower() for proto in PROTOCOLS):
                            proxy_set.add(decoded_str)
                            print(f"✅ 成功解码 Base64 内容：{decoded_str}")
                except Exception:
                    pass  # 忽略解码错误

        else:
            print(f"❌ {url} 访问失败，状态码: {response.status_code}")

    except Exception as e:
        print(f"⚠️ 访问 {url} 时出错: {e}")

# 只有找到代理数据时才写入文件
if proxy_set:
    with open("decoded_output.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(proxy_set) + "\n")
    print(f"🎉 处理完成，共收集 {len(proxy_set)} 个代理地址，已保存到 decoded_output.txt")
else:
    print("❌ 没有找到有效的代理数据")
