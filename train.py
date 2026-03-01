import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
import os

def train_model():
    # 1. 데이터 로드
    data_path = 'dataset.csv'
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found.")
        return

    df = pd.read_csv(data_path)
    
    # 2. 피처 전처리: 부서명, 제목, 본문 내용을 합쳐서 하나의 텍스트 데이터로 만듦
    # 실제 환경에서는 형태소 분석(MeCab 등)을 사용하는 것이 좋으나, 여기선 간단히 공백 기반으로 처리
    df['combined_text'] = df['requester_dept'] + " " + df['title'] + " " + df['content']
    
    X = df['combined_text']
    y = df['operator']

    # 3. 데이터셋 분리 (샘플이 적으므로 여기선 소량만 테스트로 활용)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. 모델 파이프라인 구축 (TF-IDF + RandomForest)
    model = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000)),
        ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
    ])

    # 5. 모델 학습
    print("Training model...")
    model.fit(X_train, y_train)

    # 6. 평가 (샘플 데이터라 정확도가 의미는 없지만 코드 구현 확인용)
    accuracy = model.score(X_test, y_test)
    print(f"Model accuracy on test set: {accuracy:.2f}")

    # 7. 모델 저장
    joblib.dump(model, 'csr_model.pkl')
    print("Model saved to csr_model.pkl")

if __name__ == "__main__":
    train_model()
