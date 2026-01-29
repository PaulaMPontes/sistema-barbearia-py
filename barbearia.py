# {
import mysql.connector

mydb = mysql.connector.connect(
host='localhost',
user='root',
password="@",
port='3306',
database='barbearia'
)

mycursor = mydb.cursor(buffered=True)

# } o código dentro da chave refere-se a conexao com o banco de dados, no caso o que esta sendo usado
#    o mysql workbench 8

#----------------------------------------------------------------------------------
from funcoes import *

print("--- Bem-vindo ao sistema da 'The Last Barber'. O que deseja? ---")
sistema()