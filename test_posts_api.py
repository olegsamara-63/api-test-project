import pytest
import requests
import json
from typing import Dict, Any

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestPostsAPI:
    """Тесты для API постов"""
    
    def test_get_all_posts(self):
        """Тест получения всех постов"""
        response = requests.get(f"{BASE_URL}/posts")
        
        # Проверка статус-кода
        assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"
        
        # Проверка структуры JSON
        posts = response.json()
        assert isinstance(posts, list), "Ответ должен быть списком"
        assert len(posts) > 0, "Список постов не должен быть пустым"
        
        # Проверка структуры первого поста
        first_post = posts[0]
        expected_fields = ['userId', 'id', 'title', 'body']
        for field in expected_fields:
            assert field in first_post, f"Отсутствует поле {field} в ответе"
        
        # Проверка типов данных
        assert isinstance(first_post['userId'], int)
        assert isinstance(first_post['id'], int)
        assert isinstance(first_post['title'], str)
        assert isinstance(first_post['body'], str)
    
    def test_get_specific_post(self):
        """Тест получения конкретного поста"""
        post_id = 1
        response = requests.get(f"{BASE_URL}/posts/{post_id}")
        
        # Проверка статус-кода
        assert response.status_code == 200
        
        # Проверка данных
        post = response.json()
        assert post['id'] == post_id, f"Ожидался id={post_id}, получен id={post['id']}"
        assert post['userId'] == 1
        assert 'title' in post and post['title'] != ""
        assert 'body' in post and post['body'] != ""
    
    def test_create_new_post(self):
        """Тест создания нового поста"""
        new_post_data = {
            "title": "Test Post",
            "body": "This is a test post body",
            "userId": 1
        }
        
        headers = {
            'Content-type': 'application/json; charset=UTF-8',
        }
        
        response = requests.post(
            f"{BASE_URL}/posts",
            headers=headers,
            data=json.dumps(new_post_data)
        )
        
        # Проверка статус-кода (API возвращает 201 для создания)
        assert response.status_code == 201
        
        # Проверка ответа
        created_post = response.json()
        assert 'id' in created_post
        assert created_post['title'] == new_post_data['title']
        assert created_post['body'] == new_post_data['body']
        assert created_post['userId'] == new_post_data['userId']
    
    def test_update_post(self):
        """Тест обновления поста"""
        post_id = 1
        update_data = {
            "title": "Updated Title",
            "body": "Updated body content",
            "userId": 1
        }
        
        headers = {
            'Content-type': 'application/json; charset=UTF-8',
        }
        
        response = requests.put(
            f"{BASE_URL}/posts/{post_id}",
            headers=headers,
            data=json.dumps(update_data)
        )
        
        assert response.status_code == 200
        
        updated_post = response.json()
        assert updated_post['id'] == post_id
        assert updated_post['title'] == update_data['title']
        assert updated_post['body'] == update_data['body']
    
    def test_delete_post(self):
        """Тест удаления поста"""
        post_id = 1
        response = requests.delete(f"{BASE_URL}/posts/{post_id}")
        
        # JSONPlaceholder всегда возвращает 200 для DELETE, даже если пост не существует
        assert response.status_code == 200
        
    
    def test_get_nonexistent_post(self):
        """Тест обработки ошибки для несуществующего поста"""
        nonexistent_id = 9999
        response = requests.get(f"{BASE_URL}/posts/{nonexistent_id}")
        
        # Проверка статус-кода для несуществующего ресурса
        assert response.status_code == 404
    
    def test_invalid_post_creation(self):
        """Тест создания поста с невалидными данными"""
        invalid_data = {
            "title": "",  # Пустой заголовок
            "body": "Test body"
        }

        headers = {
            'Content-type': 'application/json; charset=UTF-8',
        }

        response = requests.post(
            f"{BASE_URL}/posts",
            headers=headers,
            data=json.dumps(invalid_data)
        )

        # JSONPlaceholder всегда возвращает 201, даже для невалидных данных
        assert response.status_code == 201
    
        # Дополнительная проверка: API все равно создает запись
        created_post = response.json()
        assert created_post['title'] == ""  # Пустой заголовок сохраняется
        assert created_post['body'] == "Test body"

    def test_posts_response_time(self):
        """Тест времени ответа API"""
        import time
        
        start_time = time.time()
        response = requests.get(f"{BASE_URL}/posts")
        end_time = time.time()
        
        response_time = end_time - start_time
        
        assert response.status_code == 200
        assert response_time < 2.0, f"Время ответа слишком большое: {response_time} секунд"