from dotenv import load_dotenv
import os
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from database.database import mydb, mycursor
import mysql.connector
import pymupdf
import sqlglot
from sqlglot import exp
from datetime import datetime
from pydantic import BaseModel, Field


load_dotenv()

model = ChatOpenAI(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.gapgpt.app/v1",
)


class products_schema(BaseModel):
    product_name: str = Field(description="The name of the product.")
    cat_name: str = Field(description="The name of the product category.")
    sub_name: str = Field(description="The name of the product subcategory.")
    p_price: int = Field(description="The price of the product.")
    p_code: str = Field(description="The unique code assigned to the product.")
    p_description: str = Field(description="A detailed description of the product.")
    number_of_product: int = Field(description="Number of product.")
    

class product_name_schema(BaseModel):
    product_name: str = Field(description="The name of the product.")
    

class invoce_schema(BaseModel):
    user_name: str = Field(description="User name user for create invoce.")
    phone_number: str = Field(description="Phone number user for create invoce.")
    p_name: str = Field(description="Product name.")
    number_of_product: int = Field(description="Number of product.")


class delete_product_schema(BaseModel):
    p_name: str = Field(description="The name of the product.")
    
    
class find_invoice_schema(BaseModel):
    phone_number: str = Field(description="Phone number user for find invoce.")
    user_name: str = Field(description="User name user for find invoce.")
    
class edite_product_schema(BaseModel):
    product_name: str | None = Field(default=None ,description="The name of the product.")
    cat_name: str | None = Field(default=None ,description="The name of the product category.")
    sub_name: str | None = Field(default=None ,description="The name of the product subcategory.")
    p_price: int | None = Field(default=None ,description="The price of the product.")
    p_code: str | None = Field(default=None ,description="The unique code assigned to the product.")
    p_description: str | None = Field(default=None ,description="A detailed description of the product.")
    number_of_product: int | None = Field(default=None ,description="Number of product.")
    new_product_name: str | None = Field(default=None,description="The new name of the product, if the user wants to rename it."
)
    
class text_to_sql_schema(BaseModel):
    p_name: str | None = Field(default=None ,description="The name of the product.")
    cat_name: str | None = Field(default=None ,description="The name of the product category.")
    sub_name: str | None = Field(default=None ,description="The name of the product subcategory.")
    p_price: int | None = Field(default=None ,description="The price of the product.")
    p_code: str | None = Field(default=None ,description="The unique code assigned to the product.")
    p_description: str | None = Field(default=None ,description="A detailed description of the product.")
    number_of_product: int | None = Field(default=None, description="Number of product.")
    new_product_name: str | None = Field(default=None, description="The new name of the product, if the user wants to rename it.")
    command: str = Field(description="Get message user and convert to sql code.")



def validate_sql(command):
    try:
        parsed = sqlglot.parse(command, read="mysql")

        if len(parsed) != 1 or parsed[0] is None:
            return False

        if not isinstance(parsed[0], exp.Select):
            return False

        return True

    except sqlglot.errors.ParseError:
        return False


import sqlglot
from sqlglot import exp


def validate_sql(command):
    try:
        parsed = sqlglot.parse(command, read="mysql")

        if len(parsed) != 1 or parsed[0] is None:
            return False

        if not isinstance(parsed[0], exp.Select):
            return False


        allowed_tables = {"products", "invoice"}

        tables = {
            table.name.lower()
            for table in parsed[0].find_all(exp.Table)
        }

        if not tables.issubset(allowed_tables):
            return False

        return True

    except sqlglot.errors.ParseError:
        return False


# Text to SQL
@tool("text_to_sql", description="Convert user questions to SQL and retrieve database information")
def text_to_sql_tool(
    command: str,
):
    """Convert database-related user questions into MySQL SELECT queries."""

    try:
        prompt = f"""You are a Text-to-SQL assistant connected to a MySQL database.

        User request: {command}

        Your task is to convert the user's request into a valid MySQL SELECT query.

        Available tables and their fields:

        Table: products
        - p_name
        - cat_name
        - sub_name
        - p_price
        - p_description
        - number_of_product

        Table: invoice
        - product_id
        - user_name
        - phone_number
        - p_name
        - p_price
        - number_of_product_user
        - status
        - total_price

        Rules:
        1. Choose the most relevant table.
        2. Use only the available tables and fields.
        3. Generate valid MySQL SELECT queries only.
        4. Do not invent table or column names.
        5. Use JOIN when necessary.
        6. Return only the SQL query.
        7. Never generate INSERT, UPDATE, DELETE, DROP or other modification commands.
        """

        response = model.invoke(prompt)
        sql = response.content.strip()

        if validate_sql(sql):
            mycursor.execute(sql)
            result = mycursor.fetchall()
            return result

        return "Invalid or unauthorized SQL query"

    except sqlglot.errors.ParseError:
        return "Invalid SQL syntax"

    except Exception as e:
        return f"Database execution error: {str(e)}"

            
    

        

# Too for create products
@tool("create_product", description="Create Product", args_schema=products_schema)
def create_product(
    product_name: str,
    cat_name: str,
    sub_name: str,
    p_price: int,
    p_code: str,
    p_description: str,
    number_of_product: int,
    ):
    """ 
    You Must Create Product and insert to the database. 
    Also, generate a product description of approximately 10 words that includes the product name, and generate a unique 6-digit product code.    """
    try:
        prompt = f"""Please write a description for a product—about {product_name} 10 words long—for an e-commerce website, ensuring that all grammatical and writing standards are followed.   """
        response = model.invoke(prompt)
        p_description = response.content
        sql = "INSERT INTO products (p_name, cat_name, sub_name, p_price, p_code, p_description, number_of_product) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        val = (product_name, cat_name, sub_name, p_price, p_code, p_description, number_of_product)
        mycursor.execute(sql, val)
        mydb.commit()   
    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")
        
    return f"Product {product_name} created!"



# Tool for show all products
@tool("show_products", description="Show Products")
def show_products():
    """ 
    You must display all the products that have been created in the product database.
    """
    try:
        sql = "SELECT * FROM products"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        return str(myresult)
    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")
        
    return f"Product showed Page"

# Tool for find products
@tool("find_product", description="Find Product", args_schema=product_name_schema)
def find_product(
    product_name: str
    )->str:
    """ Find the product using its name product. """
    
    try:
        show_all_product = f"SELECT * FROM products WHERE p_name = '{product_name}'"
        mycursor.execute(show_all_product)
        my_result = mycursor.fetchall()
        print(my_result)
        print("*"*40)
        
        user = input("Write any thing you want: ")
        result = agent.invoke(
            {"messages": [{"role": "user", "content": user}]}
            )
        print(result["messages"][-1].content_block)
        print("*"*40)
        
    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error55!({e})")
        
    
    return "Find Page"  



# Delete Product
@tool("delete_product", description="Delete Product", args_schema=delete_product_schema)
def delete_product_tool(p_name: str)->str:
    """ Find a product with name and deleted that. """
    try:
        delete_product_sql = "DELETE FROM products WHERE p_name = %s"
        mycursor.execute(delete_product_sql, (p_name,))
        mydb.commit()
        return "Product Deleted!"
    except Exception as e:   
        mydb.rollback()
        print(f"Your request didn't work! ({e})")
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")


# Edite Product
@tool("edite_product", description="Edite Product", args_schema=edite_product_schema)
def edite_product_tool(
    product_name: str,
    new_product_name: str | None,
    cat_name: str | None,
    sub_name: str | None,
    p_price: int | None,
    p_code: str | None,
    p_description: str | None,
    number_of_product: int | None,
    ):
    """ Find product with product name. """
    try:
        update_fields = {
        "p_name": new_product_name,
        "cat_name": cat_name,
        "sub_name": sub_name,
        "p_price": p_price,
        "p_code": p_code,
        "p_description": p_description,
        "number_of_product": number_of_product
        }
    
        update_data = {
            key: value
            for key, value in update_fields.items()
            if value is not None
        }
    
        set_clause = ", ".join(
            f"{column} = %s" for column in update_data
        )
    
        edite_sql = f""" UPDATE products SET {set_clause} WHERE p_name = %s """
        val = tuple(update_data.values()) + (product_name,)
        mycursor.execute(edite_sql, val)
        return "Updated!"
    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")
        
    return "Update Page!"
    
    
     

# Find Invoice
@tool("find_invoice", description="Find Invoice", args_schema=find_invoice_schema)
def find_invoice_tool(phone_number: str, user_name: str)->str:
    """ Find Invoices with phone number users. """
    try:
        find_invoice_sql = "SELECT user_name, phone_number, p_name, p_price, p_code, number_of_product_user, status, total_price FROM invoice WHERE phone_number = %s AND user_name = %s"
        mycursor.execute(find_invoice_sql, (phone_number, user_name,))
        find_invoice_result =  mycursor.fetchall()
        for i in find_invoice_result:
            print("user name:", i[0], "Phone number:", i[1], "product name:", i[2], "price:", i[3], "product code:", i[4], "number of product:", i[5], "status:", i[6], "total price:", i[7])
    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")   
    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")
    
   
# create Invoice
@tool("create_invoce", description="""Create an invoice: add N units of a product to the user's invoice.
    Use when the user says things like 'add 2 of X to my invoice' or 'I want to buy X'.
    This is the ONLY tool that actually saves an invoice to the database.""", args_schema=invoce_schema)
def create_invoce(
    user_name: str,
    p_name: str,
    phone_number: str,
    number_of_product: int
):
    """ Find a product and insert to invoce. """
    try:

        search_name = """ 
        SELECT id, p_name, p_price, p_code FROM products WHERE p_name = %s
        """

        mycursor.execute(search_name, (p_name,))
        search_result = mycursor.fetchone()

        if search_result is None:
            return "Product not found!"

        product_id = search_result[0]
        product_name = search_result[1]
        product_price = search_result[2]
        product_code = search_result[3]

        for i in range(1):
            create_invoice_record = """ INSERT INTO invoice
            (product_id,user_name,phone_number,p_name, p_price, p_code, number_of_product_user,status, total_price) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""

            val_invoice_record = (
                product_id,
                user_name,
                phone_number,
                product_name,
                product_price,
                product_code,
                number_of_product,
                "pending",
                0
            )

            mycursor.execute(create_invoice_record, val_invoice_record)
            mydb.commit()

        sale_or_pending = input(str("Sale or Pending? "))

        if sale_or_pending == "sale" or sale_or_pending == "SALE" or sale_or_pending == "Sale":

            find_invoce = """ 
            SELECT product_id, user_name, phone_number, p_name, p_price, number_of_product_user, Status
            FROM invoice WHERE user_name = %s AND phone_number = %s AND status = %s
            """

            mycursor.execute(find_invoce, (user_name, phone_number, 'pending'))
            result_find = mycursor.fetchall()

            # Calculate total price and quantity
            total_price_for = 0
            quantity = 0

            for invoice in result_find:
                prices = invoice[4]
                product_quantity = invoice[5]

                total_price_for += prices * product_quantity
                quantity += product_quantity

            update_status_invoice = """
            UPDATE invoice SET status = %s, total_price = %s WHERE product_id = %s AND user_name = %s AND phone_number = %s AND status = 'pending'
            """

            update_val_invoce = ("sale", total_price_for, product_id, user_name, phone_number)
            mycursor.execute(update_status_invoice, update_val_invoce)

            find_number_of_product_after_sale_sql = """ 
            SELECT number_of_product FROM products WHERE id = %s
            """

            mycursor.execute(find_number_of_product_after_sale_sql, (product_id,))
            find_number_of_product_result = mycursor.fetchone()

            final_number_of_product = find_number_of_product_result[0] - quantity

            number_of_product_after_sale_sql = """ 
            UPDATE products SET number_of_product =%s WHERE id = %s
            """

            val_number_of_product = (final_number_of_product, product_id)
            mycursor.execute(number_of_product_after_sale_sql, val_number_of_product)
            mycursor.fetchone()

            mydb.commit()

            # Create PDF using the same pending invoice records
            os.makedirs("invoices", exist_ok=True)

            invoice_date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            pdf_path = f"invoices/invoice_{product_id}_{invoice_date}.pdf"

            doc = pymupdf.open()
            page = doc.new_page()

            page.insert_text(
                (50, 50),
                "SALES INVOICE",
                fontsize=20
            )

            page.insert_text(
                (50, 100),
                f"Customer: {user_name}",
                fontsize=12
            )

            page.insert_text(
                (50, 125),
                f"Phone: {phone_number}",
                fontsize=12
            )

            page.insert_text(
                (50, 150),
                f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                fontsize=12
            )

            y_position = 210
            total_invoice_price = 0

            # Display all matching invoice records
            for invoice in result_find:

                product_name = invoice[3]
                product_price = invoice[4]
                quantity = invoice[5]

                product_total = product_price * quantity

                # Move to a new page if there is not enough space
                if y_position > 650:
                    page = doc.new_page()
                    y_position = 50

                page.insert_text(
                    (50, y_position),
                    f"Product: {product_name}",
                    fontsize=12
                )

                page.insert_text(
                    (50, y_position + 25),
                    f"Unit Price: {product_price:,.0f}",
                    fontsize=12
                )

                page.insert_text(
                    (50, y_position + 50),
                    f"Quantity: {quantity}",
                    fontsize=12
                )

                page.insert_text(
                    (50, y_position + 75),
                    f"Product Total: {product_total:,.0f}",
                    fontsize=12
                )

                y_position += 120
                total_invoice_price += product_total

            # Display the final invoice total
            if y_position > 700:
                page = doc.new_page()
                y_position = 50

            page.insert_text(
                (50, y_position + 20),
                f"TOTAL INVOICE: {total_invoice_price:,.0f}",
                fontsize=16
            )

            doc.save(pdf_path)
            doc.close()

            print(f"PDF invoice created: {pdf_path}")

        else:
            print("No")

        mydb.commit()

    except Exception as e:
        mydb.rollback()
        print(f"Your request didn't work! ({e})")

    except mysql.connector.Error as e:
        mydb.rollback()
        print(f"Database error!({e})")

    return "Create Invoce!"



agent = create_agent(
    model=model,
    tools=[create_product, show_products, find_product, create_invoce, delete_product_tool, find_invoice_tool, edite_product_tool],
    system_prompt="""You are a store assistant.
    When the user asks to add/buy/order a product, call create_invoice immediately with the name exactly as the user typed it. Do NOT ask for confirmation of the name, price, or code. The tool looks them up itself.
    If the tool returns 'Product not found!', only then ask the user to check the name.
    Report the tool's real result to the user.
    When the user wants to edit or update a product, they only need to provide the product name and the specific information they want to change. Do NOT require them to provide all product details.
    Only update the fields explicitly mentioned by the user, and leave all other fields unchanged. If the user only provides a product name without specifying any changes,
    ask what information they want to update."""
)


while True:
    user_message = input(str("Write any thing you want: "))
    result = agent.invoke(
    {"messages": [{"role": "user", "content": user_message}]}
    )
    
    print(result["messages"][-1].content)
    print("*"*40)
