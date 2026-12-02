
import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",
    port=3306,
    database="ai_management",
)

mycursor = mydb.cursor()

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INT AUTO_INCREMENT PRIMARY KEY,
        p_name VARCHAR(255),
        cat_name VARCHAR(255),
        sub_name VARCHAR(255),
        p_price INT,
        p_code VARCHAR(255),
        p_description TEXT,
        number_of_product INT
    )
""")


mycursor.execute("""
    CREATE TABLE IF NOT EXISTS user (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_name VARCHAR(255),
        phone_number VARCHAR(255)
    )
""")


mycursor.execute("""
    CREATE TABLE IF NOT EXISTS invoice (
        id INT AUTO_INCREMENT PRIMARY KEY,
        product_id VARCHAR(255),
        user_name VARCHAR(255),
        phone_number VARCHAR(255),
        p_name VARCHAR(255),
        p_price INT,
        p_code VARCHAR(255),
        number_of_product_user INT,
        Status VARCHAR(255),
        total_price INT
    )
""")

mycursor.execute(""" 
    CREATE TABLE IF NOT EXISTS backup_invoice (             
        id INT AUTO_INCREMENT PRIMARY KEY,
        product_id VARCHAR(255),
        user_name VARCHAR(255),
        phone_number VARCHAR(255),
        p_name VARCHAR(255),
        p_price INT,
        p_code VARCHAR(255),
        number_of_product_user INT,
        Status VARCHAR(255),
        total_price INT   
        )        
    """)



