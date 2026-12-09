from pymysql import *
from services import *

def get_connection():
    return connect(host='localhost',user='root',password='YOUR_MYSQL_PASSWORD',db='Hospital',cursorclass=cursors.DictCursor)
    
def add_doctors(doctor:Doctor):
    q = "insert into doctors(name,specialization,experience,consultation_fee,email,availability) values(%s,%s,%s,%s,%s,%s)"
    v = (doctor.name,doctor.specialization,doctor.experience,doctor.consultation_fee,doctor.email,doctor.availability)
    con = get_connection()
    cur = con.cursor()
    r = cur.execute(q,v)
    con.commit()
    con.close()
    return r

def get_all_doctors():
    con = get_connection()
    cur = con.cursor()
    r = cur.execute('select * from doctors')
    data = cur.fetchall()
    con.close()
    return data

def get_doctor_by_id(id:int):
    q = 'select * from doctors where id=%s'
    con = get_connection()
    cur = con.cursor()
    r = cur.execute(q,(id,))
    data = cur.fetchone()
    con.close()
    return data

def delete_doctor(id:int):
    q = 'delete from doctors where id = %s'
    con = get_connection()
    cur = con.cursor()
    r = cur.execute(q,(id,))
    con.commit()
    con.close()
    return r

def update_doctor(id:int,doctor:Doctor):
    con = get_connection()
    q = "update doctors set experience = %s,consultation_fee = %s,availability = %s where id = %s"
    v = (doctor.experience,doctor.consultation_fee,doctor.availability,id)
    cur = con.cursor()
    r = cur.execute(q,v)
    con.commit()
    con.close()
    return r
