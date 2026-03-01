import requests
import json
import time
import subprocess
import os

def test_api():
    # 1. API 서버를 백그라운드에서 실행
    print("Starting API server...")
    server_process = subprocess.Popen(
        ["./venv/bin/python", "-m", "uvicorn", "app:app", "--host", "127.0.0.1", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # 서버 기동 대기
    time.sleep(5)
    
    try:
        # 2. 테스트 요청 데이터 준비
        test_data = {
            "requester_name": "최하나",
            "requester_dept": "인사팀",
            "title": "Wi-Fi",
            "content": "무료 인터넷"
        }
        
        # 3. API 호출
        print(f"Sending request to API: {json.dumps(test_data, ensure_ascii=False, indent=2)}")
        try:
            response = requests.post("http://127.0.0.1:8000/predict", json=test_data, timeout=5)
            
            if response.status_code == 200:
                print("Response success!")
                print(f"Recommended Operator: {response.json()['recommended_operator']}")
            else:
                print(f"Response failed: {response.status_code}")
                print(response.text)
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to API server. Printing server output:")
            # 서버 에러 출력 확인을 위해 잠시 대기
            time.sleep(1)
            stdout, stderr = server_process.communicate()
            print("STDOUT:", stdout.decode())
            print("STDERR:", stderr.decode())
            
    finally:
        # 4. 서버 종료
        if server_process.poll() is None:
            print("Stopping API server...")
            server_process.terminate()
            server_process.wait()

if __name__ == "__main__":
    test_api()
