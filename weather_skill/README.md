# 天气查询 Skill

## 功能
根据城市名称返回天气信息（当前为模拟数据）

## 使用方法
```python
from weather_checker import get_weather

result = get_weather("北京")
print(result)
```

## 输出示例
```json
{
    "city": "北京",
    "temperature": "15°C",
    "condition": "晴天",
    "status": "success"
}
```

## 作者
AI PM 学习项目 - 第一个 Skill