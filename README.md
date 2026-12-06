목표. flag 찾기
찾는 방법. flag.txt를 읽어오는 경로 알기
그럼 어떻게 아냐? flag.txt가 어디에있는지, 어디로 가는지 알기
코드에서 flag.txt 파일은 FLAG문자에 담김
그럼 FLAG 문자는 어디에 있고 어디에서 열 수 있느냐?
return값에서 FLAG를 flag로 반환하여 html로 출력 하는 것을 확인함
그럼 출력된 flag는 어느 때 출력되느냐? FLAG문자를 flag로 넣어 조건에 일치한 경우 html에 출력하는 경우를 확인함
그 조건 dr\w{5,7}e\d+am@[a-z]{3,7}\.\w+
dr : dr 문자가 그대로 와야함
/w[5,7} : 영문,_ 이(가) 5개 이상 7개 이하로 와야함 ex) abcde
e : e 문자가 그대로 와야함
/d+ : 연속된 자연수가 1개 이상 와야함 ex) 12
am : am이 들어가있어야함
@ : @이 들어가있어야함
[a-z]{3,7} : a~z까지 3개이상 7개이하로 있어야함 ex) abcde
/. : 이스케이프 문자로 . 이 와야함
\W+ : 영문자,_ 가 1개 이상 와야함 ex) a
위 조건을 전부 이으면 "drabcdee12am@abcde.a"
drabcdee12am@abcde.a를 input_val에서 찾아 매치를 시킴
if 조건에 맞기 때문에FLAG를 flag에 넣어 출력시킴
그럼 flag를 찾을 수 있음
