⚙️ 설치 및 실행 방법
1. 저장소 클론
```bash
git clone https://github.com/your-username/Django-practice.git
cd Django-practice
```

2. 가상환경 생성 및 활성화
 ```bash
python -m venv venv
source venv/bin/activate    # Mac/Linux
venv\Scripts\activate       # Windows
```

3. 의존성 설치
 ```bash
pip install -r requirements.txt
```
4. 마이그레이션 적용
```bash
python manage.py migrate
```
5. 개발 서버 실행
```bash
python manage.py runserver
```

서버가 정상 실행되면 " http://127.0.0.1:8000 "  에서 확인할 수 있습니다.

📝 학습 포인트

Django 프로젝트 생성 및 앱 구조 이해

모델(Model) 정의 및 ORM을 통한 DB CRUD

URLconf와 뷰(View) 매핑

템플릿(Template)을 이용한 기본 렌더링

Django Admin을 활용한 관리 기능

📌 앞으로 개선할 점

REST API 연습 (Django REST Framework 적용)

사용자 인증/권한 기능 추가

배포 환경 실습 (Heroku, AWS 등)


---

👉 이렇게 하면 혼자 실습한 프로젝트라도 깔끔하게 정리돼요.  
제가 이 README를 조금 더 **학습 포트폴리오처럼 보이게** 다듬어드릴까요, 아니면 그냥 **가볍게 연습 기록용** 느낌으로
