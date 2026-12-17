import requests
import math
import sys
from io import StringIO
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
def attendance(user,pws):
    session=requests.session()

    print(user,pws)
    url="https://sctce.etlab.in/user/login"

    payload={
        "LoginForm[username]":user,
        "LoginForm[password]":pws,
        "yt0":""
    }

    response=session.post(url,data=payload)
    print(response.status_code)
    print(response.url)
    if response.status_code==200:
        print("login sucesses")

        sub_url=r"https://sctce.etlab.in/ktuacademics/student/subject"

        subject_response=session.get(url=sub_url)

        sub_tables=pd.read_html(StringIO(subject_response.text))

        subjects=sub_tables[0]
        attendance=pd.DataFrame(subjects[["Subject","Attendance (%)"]])
        # print(attendance.shape)
        attendance_json=[]
        for i in attendance.itertuples():
            # print(i[2],len(i[2]))
            attendance_text = i[2]
            print(attendance)
            attended_text,remaining = attendance_text.split("/")
            total_text = remaining.split("(")[0]
            print(attendance_text,total_text)
            Attended = int(attended_text)
            total = int(total_text)
            if total == 0:
                precentage = None
            else:
                precentage = (Attended / total) * 100
                decimal=precentage%1
                if decimal>0.5:
                    precentage=math.ceil(precentage)
                else:
                    precentage=math.floor(precentage)
            dict={"subject":i[1],
             "attended":Attended,
             "total_classes":total,
             "total_attendance":precentage}

            attendance_json.append(dict)
    session.close()
    return attendance_json