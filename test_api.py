from fastapi.testclient import TestClient
from main import app

# 使用 TestClient 模拟浏览器/Postman 发送请求
client = TestClient(app)

def test_predict_success():
    """测试正向逻辑：上传 jpg 图片应该成功"""
    response = client.post(
        "/api/predict",
        json={"image_name": "test_car", "file_type": "jpg"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert len(response.json()["objects"]) > 0

def test_predict_invalid_file():
    """测试异常逻辑：上传 txt 文件应该被拦截报错 415"""
    response = client.post(
        "/api/predict",
        json={"image_name": "fake_image", "file_type": "txt"}
    )
    assert response.status_code == 415
    assert response.json()["detail"] == "Unsupported file type"