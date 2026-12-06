#!/usr/bin/python3 #셰뱅이니까 스크립트 파일을 프로그램으로써 실행
from flask import Flask, request, render_template #플라스크로부터, 서버구조, 입력에대한 반환값, html파일을 따로 구분하여 템플릿을 불러옴
import re # 패턴 감지 모듈 불러옴

app = Flask(__name__) # 이 스크립트 파일은 직접실행되는게 아닌 불러와 실행되는 파일임

try: # 아래 코드를 실행하고 오류가 날 경우 except부분으로 가 코드를 실행
    FLAG = open("./flag.txt", "r").read()# FLAG에 읽기 전용으로 ./flag.txt파일을 열어  FLAG에 넣는다
except: # 아닐 경우
    FLAG = "[**FLAG**]"# FLAG 에 "[**FLAG**]" 대입

@app.route("/", methods = ["GET", "POST"]) # 루트의 경로로 GET, POST방식으로 index함수에 연결
def index(): # index함수 생성
    input_val = "" # 변수에 공백을 대입(변수 초기화)
    if request.method == "POST": # 만일 요청 받은 방식의 방법이 POST방식이라면
        input_val = request.form.get("input_val", "")# input_val에 input_val으로 받은 요청이 있다면 공백을 대입
        m = re.match(r'dr\w{5,7}e\d+am@[a-z]{3,7}\.\w+', input_val) #  m에 input_val에 입력받은 값에 dr이 바로 와야하고 영문자가 5개 이상 7개 이하여야하고, 문자 e가 와야하고, 이어지는 자연수가 1개 이상 와야하고, a~z까지 3개이상 7개 이하가와야함 draaaaaae11am@aaaa.a
        if m: # 만일 m 이 none이 아닐 경우
            return render_template("index.html", pre_txt=input_val, flag=FLAG) # inedex.html파일에서 input_val값을 pre_txt에, FLAG를 flag에 넣어 값을 반환함
    return render_template("index.html", pre_txt=input_val, flag='?') # inedex.html파일에서 input_val값을 pre_txt에, FLAG를 ?를 보내  값을 반환함

app.run(host="0.0.0.0", port=8000) # 어디에서든 접근 가능하고 8000포트로 들어 올 수 있음
