import pandas as pd
import random

# 담당자별 특화 업무 정의
operators = {
    "김철수": {
        "depts": ["IT지원팀", "개발1팀", "개발2팀", "재무팀"],
        "titles": ["PC 전원 문제", "모니터 불량", "마우스 인식 불가", "키보드 고장", "노트북 대여", "프린터 연결"],
        "contents": ["전원이 안 들어옵니다.", "화면이 깜빡거려요.", "클릭이 잘 안 됩니다.", "자판 일부가 입력되지 않아요.", "외근용 노트북 신청합니다.", "복합기 인쇄가 안 됩니다."]
    },
    "박지민": {
        "depts": ["인사팀", "기획팀", "법무팀", "마케팅팀"],
        "titles": ["계정 생성", "권한 신청", "출입 카드 재발급", "소프트웨어 설치", "비밀번호 초기화"],
        "contents": ["신규 입사자 ID 만들어주세요.", "게시판 쓰기 권한 요청합니다.", "카드를 분실했습니다.", "MS 오피스 설치가 필요해요.", "로그인 5회 실패로 잠겼습니다."]
    },
    "최수진": {
        "depts": ["영업1팀", "영업2팀", "글로벌영업본부", "기획팀"],
        "titles": ["네트워크 오류", "VPN 접속 불가", "ERP 로그인 에러", "Wi-Fi 속도", "사내 메일 수신 불량"],
        "contents": ["망 연결이 자꾸 끊깁니다.", "재택 근무 접속이 안 돼요.", "시스템 접속 시 로그아웃 됩니다.", "무선 인터넷이 너무 느려요.", "외부 메일이 안 들어옵니다."]
    }
}

def generate_data(num_records=60):
    data = []
    names = ["홍길동", "이영희", "김철수", "조민수", "박영수", "정다은", "심현우", "유승호", "최하나", "강동원", "이민정", "박보검", "김태리", "공유", "수지"]
    
    for _ in range(num_records):
        op_name = random.choice(list(operators.keys()))
        op_info = operators[op_name]
        
        data.append({
            "requester_name": random.choice(names),
            "requester_dept": random.choice(op_info["depts"]),
            "title": random.choice(op_info["titles"]),
            "content": random.choice(op_info["contents"]),
            "operator": op_name
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_data(60)
    # 기존 데이터와 합치기 (있다면)
    try:
        existing_df = pd.read_csv('dataset.csv')
        df = pd.concat([existing_df, df], ignore_index=True)
    except FileNotFoundError:
        pass
        
    df.to_csv('dataset_expanded.csv', index=False)
    print(f"Generated {len(df)} records in dataset_expanded.csv")
