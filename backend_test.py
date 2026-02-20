import requests
import sys
import json
from datetime import datetime

class ToDoAPITester:
    def __init__(self, base_url="https://do-list-5.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_base = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def run_test(self, name, method, endpoint, expected_status, data=None):
        """Run a single API test"""
        url = f"{self.api_base}/{endpoint}" if endpoint else f"{self.api_base}/"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=10)

            success = response.status_code == expected_status
            
            result = {
                "test_name": name,
                "method": method,
                "url": url,
                "expected_status": expected_status,
                "actual_status": response.status_code,
                "success": success,
                "timestamp": datetime.now().isoformat()
            }

            try:
                result["response_data"] = response.json()
            except:
                result["response_data"] = response.text

            self.test_results.append(result)

            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                if hasattr(response, 'json'):
                    try:
                        resp_json = response.json()
                        if isinstance(resp_json, list):
                            print(f"   Response: {len(resp_json)} items")
                        else:
                            print(f"   Response: {resp_json}")
                    except:
                        pass
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text}")

            return success, response.json() if response.text else {}

        except requests.RequestException as e:
            print(f"❌ Failed - Network Error: {str(e)}")
            result = {
                "test_name": name,
                "method": method,
                "url": url,
                "expected_status": expected_status,
                "actual_status": "ERROR",
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
            self.test_results.append(result)
            return False, {}

    def test_root_endpoint(self):
        """Test root API endpoint"""
        return self.run_test("Root Endpoint", "GET", "", 200)

    def test_get_tasks_empty(self):
        """Test getting tasks when database is empty"""
        return self.run_test("Get Tasks (Empty)", "GET", "tasks", 200)

    def test_create_task(self, task_text):
        """Create a task"""
        success, response = self.run_test(
            "Create Task",
            "POST",
            "tasks",
            200,  # Based on server.py, create_task returns Task object with 200 status
            data={"text": task_text}
        )
        return response.get('id') if success else None, response

    def test_get_tasks(self):
        """Get all tasks"""
        return self.run_test("Get All Tasks", "GET", "tasks", 200)

    def test_update_task(self, task_id, completed):
        """Update task completion status"""
        success, response = self.run_test(
            f"Update Task ({task_id})",
            "PUT",
            f"tasks/{task_id}",
            200,
            data={"completed": completed}
        )
        return success, response

    def test_delete_task(self, task_id):
        """Delete a task"""
        return self.run_test(
            f"Delete Task ({task_id})",
            "DELETE", 
            f"tasks/{task_id}",
            200
        )

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist"""
        return self.run_test(
            "Delete Nonexistent Task",
            "DELETE",
            "tasks/nonexistent-id",
            404
        )

def main():
    print("🚀 Starting To-Do API Backend Tests")
    print("=" * 50)
    
    tester = ToDoAPITester()
    
    # Test 1: Root endpoint
    tester.test_root_endpoint()
    
    # Test 2: Get tasks when empty
    tester.test_get_tasks_empty()
    
    # Test 3: Create a task
    task_id_1, task_1 = tester.test_create_task("Test Task 1")
    
    # Test 4: Create another task
    task_id_2, task_2 = tester.test_create_task("Test Task 2")
    
    # Test 5: Get all tasks (should now have 2)
    tester.test_get_tasks()
    
    # Test 6: Update first task to completed
    if task_id_1:
        tester.test_update_task(task_id_1, True)
    
    # Test 7: Update second task to completed then back to incomplete
    if task_id_2:
        tester.test_update_task(task_id_2, True)
        tester.test_update_task(task_id_2, False)
    
    # Test 8: Get all tasks again to verify updates
    tester.test_get_tasks()
    
    # Test 9: Delete first task
    if task_id_1:
        tester.test_delete_task(task_id_1)
    
    # Test 10: Try to delete non-existent task (should get 404)
    tester.test_delete_nonexistent_task()
    
    # Test 11: Get tasks again to verify deletion
    tester.test_get_tasks()
    
    # Test 12: Clean up remaining task
    if task_id_2:
        tester.test_delete_task(task_id_2)
    
    # Final summary
    print(f"\n📊 Backend Test Results")
    print("=" * 50)
    print(f"Tests passed: {tester.tests_passed}/{tester.tests_run}")
    print(f"Success rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
    
    # Save detailed results
    with open('/app/test_reports/backend_test_results.json', 'w') as f:
        json.dump(tester.test_results, f, indent=2)
    
    if tester.tests_passed == tester.tests_run:
        print("\n✅ All backend tests passed!")
        return 0
    else:
        print(f"\n❌ {tester.tests_run - tester.tests_passed} tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())