#!/usr/bin/env python3
"""
StarChild API 测试脚本
"""
import base64
import requests
import sys

API_URL = "http://localhost:1337"

def image_to_base64(image_path):
    """将图片转换为base64"""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def test_api():
    """测试API"""
    print("="*50)
    print("🌟 StarChild API 测试")
    print("="*50)

    # 1. 测试健康检查
    print("\n1️⃣ 测试服务状态...")
    try:
        response = requests.get(f"{API_URL}/index", timeout=5)
        if response.status_code == 200:
            print(f"   ✅ 服务正常: {response.json()['message']}")
        else:
            print(f"   ❌ 服务异常: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ 连接失败: {e}")
        return False

    # 2. 测试圆形识别
    print("\n2️⃣ 测试圆形识别...")
    test_image = "/Users/guxinyu/StarChild_Project/StarChild/CVModule/test/round/round01.jpg"
    try:
        img_b64 = image_to_base64(test_image)
        response = requests.post(
            f"{API_URL}/api/getPrediction",
            json={"gt": "r", "img_b64": img_b64},
            timeout=30
        )
        result = response.json()
        if result['status'] == 0:
            match = "✅ 匹配" if result['message'] else "❌ 不匹配"
            print(f"   {match} (圆形)")
            print(f"   返回数据大小: {len(result['data'])} 字符")
        else:
            print(f"   ❌ 错误: {result['message']}")
    except Exception as e:
        print(f"   ❌ 测试失败: {e}")

    # 3. 测试正方形识别
    print("\n3️⃣ 测试正方形识别...")
    test_image = "/Users/guxinyu/StarChild_Project/StarChild/CVModule/test/square/square01.jpg"
    try:
        img_b64 = image_to_base64(test_image)
        response = requests.post(
            f"{API_URL}/api/getPrediction",
            json={"gt": "s", "img_b64": img_b64},
            timeout=30
        )
        result = response.json()
        if result['status'] == 0:
            match = "✅ 匹配" if result['message'] else "❌ 不匹配"
            print(f"   {match} (正方形)")
        else:
            print(f"   ❌ 错误: {result['message']}")
    except Exception as e:
        print(f"   ❌ 测试失败: {e}")

    # 4. 测试三角形识别
    print("\n4️⃣ 测试三角形识别...")
    test_image = "/Users/guxinyu/StarChild_Project/StarChild/CVModule/test/triangle/triangle01.jpg"
    try:
        img_b64 = image_to_base64(test_image)
        response = requests.post(
            f"{API_URL}/api/getPrediction",
            json={"gt": "t", "img_b64": img_b64},
            timeout=30
        )
        result = response.json()
        if result['status'] == 0:
            match = "✅ 匹配" if result['message'] else "❌ 不匹配"
            print(f"   {match} (三角形)")
        else:
            print(f"   ❌ 错误: {result['message']}")
    except Exception as e:
        print(f"   ❌ 测试失败: {e}")

    print("\n" + "="*50)
    print("✨ 测试完成！")
    print("="*50)
    print(f"\n现在可以在浏览器访问: http://localhost:8080")
    return True

if __name__ == "__main__":
    test_api()
