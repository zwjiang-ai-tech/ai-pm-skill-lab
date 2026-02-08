# weather_checker.py
"""
最简单的天气查询 Skill
功能：根据城市名返回模拟的天气信息
"""

def get_weather(city: str) -> dict:
    """
    查询城市天气（模拟数据）
    
    参数:
        city: 城市名称
    
    返回:
        包含天气信息的字典
    """
    # 这里用模拟数据，实际可以调用天气API
    weather_data = {
        "北京": {"temperature": "15°C", "condition": "晴天"},
        "上海": {"temperature": "18°C", "condition": "多云"},
        "深圳": {"temperature": "25°C", "condition": "小雨"}
    }
    
    if city in weather_data:
        return {
            "city": city,
            "temperature": weather_data[city]["temperature"],
            "condition": weather_data[city]["condition"],
            "status": "success"
        }
    else:
        return {
            "city": city,
            "status": "error",
            "message": f"未找到{city}的天气数据"
        }

def main():
    """测试函数"""
    print("=== 天气查询 Skill 测试 ===")
    cities = ["北京", "上海", "广州"]
    
    for city in cities:
        result = get_weather(city)
        if result["status"] == "success":
            print(f"{result['city']}: {result['temperature']}, {result['condition']}")
        else:
            print(f"{result['city']}: {result['message']}")

if __name__ == "__main__":
    main()