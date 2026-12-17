import pymysql

connection_obj = pymysql.connect(
    user= 'root',
    password= 'root',
    host= 'localhost',
    port= 3306,
    database= 'promptresponse'
)
# print(connection_obj)

cursor_obj = connection_obj.cursor()
# print(cursor_obj)

# cursor_obj.execute('create database information')
# print('Database created')

# cursor_obj.execute('create table info(prompt varchar(100), response varchar(100))')
# print('Table created')

import os
os.environ['API_ASSIGNMENT']
from langchain_google_genai import ChatGoogleGenerativeAI
model = ChatGoogleGenerativeAI(
    api_key = os.environ['API_ASSIGNMENT'],
    model = "gemini-3.5-flash-lite"
)
prompt = input()
res = model.invoke(prompt).content[0]['text']

qry = 'insert into info(prompt,response) values(%s,%s)'

vals = [prompt,res]

cursor_obj.executemany(qry,vals)
connection_obj.commit()
