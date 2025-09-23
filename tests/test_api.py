import requests

BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing Eunoia API...")
    print("=" * 50)
    
    print("1. Check API...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"✅ API working: {response.json()['message']}")
    except Exception as e:
        print(f"❌ API unavailable: {str(e)}")
        return False
    
    print("\n2. Creating a task...")
    task_data = {
        "title": "Изучить FastAPI",
        "description": "Освоить основы FastAPI для проекта",
        "duration": 120,
        "priority": "High"
    }
    try:
        response = requests.post(f"{BASE_URL}/tasks/", json=task_data)
        result = response.json()
        task_id = result["task"]["id"]
        print(f"✅ Task has been created: {result['task']['title']}")
    except Exception as e:
        print(f"❌ Task creation error: {str(e)}")
        return False
    
    print("\n3. Getting all tasks...")
    try:
        response = requests.get(f"{BASE_URL}/tasks/")
        result = response.json()
        print(f"✅ Tasks found: {result['total_tasks']}")
        for task in result["tasks"]:
            status = "🏁" if task["is_completed"] else "🔜"
            print(f"{status} {task['title']} ({task['priority']})")
    except Exception as e:
        print(f"❌ Error receiving tasks: {str(e)}")
        return False
    
    print("\n4. Completing a task...")
    completion_data = {
        "actual_duration": 150,
        "notes": "Заняло больше времени, чем ожидалось"
    }
    try:
        response = requests.put(f"{BASE_URL}/tasks/{task_id}/complete", json=completion_data)
        result = response.json()
        print(f"✅ Task is completed: {result['message']}")
    except Exception as e:
        print(f"❌ Task completion error: {str(e)}")
        return False
    
    print("\n5. Deleting storage...")
    try:
        response = requests.delete(f"{BASE_URL}/reset/")
        result = response.json()
        print(f"✅ {result['message']}")
    except Exception as e:
        print(f"Storage cleanup error: {str(e)}")
        return False
    
    print("\n6. Checking execution logs...")
    try:
        response = requests.get(f"{BASE_URL}/execution-logs/")
        result = response.json()
        print(f"✅ Logs found: {result['total_logs']}")
        if result["logs"]:
            for log in result["logs"]:
                print(log)
    except Exception as e:
        print(f"❌ Error receiving logs: {str(e)}")
        return False
    
    print("\n🎉 All tests passed successfully!")
    return True

if __name__ == "__main__":
    test_api()