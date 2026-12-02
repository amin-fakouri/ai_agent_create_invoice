# AI Store Assistant

An AI-powered store assistant built with Python, LangChain, and MySQL. This project demonstrates how an AI agent can interact with a store database, manage products, create customer invoices, and generate PDF sales invoices through natural-language instructions.

---

## Features

### Product management
- Create products in the MySQL database
- Display all products
- Search for products by name
- Generate product descriptions with an LLM

### Invoice management
- Find a product by name and add it to a customer's invoice
- Store customer and product details in MySQL
- Mark invoices as pending or process them as sales
- Calculate invoice totals
- Update product inventory after a sale

### PDF invoice generation
- Generate a sales invoice PDF when a pending invoice is processed as a sale
- Include customer details, date, product details, quantity, and prices
- Save generated PDFs in the `invoices/` directory

### AI agent and tools
- Use a LangChain agent to choose and call the available store tools
- Use structured tool arguments validated with Pydantic

---

## Technologies & Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| LangChain (`langchain`) | Creating the agent and integrating tools |
| LangChain OpenAI integration (`langchain-openai`) | Connecting the model through an OpenAI-compatible API |
| GapGPT API service | API provider used to access the GPT-4o model |
| GPT-4o | Language model configured in the project |
| python-dotenv | Loading configuration from a `.env` file |
| mysql-connector-python | Connecting Python to MySQL |
| MySQL | Storing product and invoice data |
| PyMuPDF (`pymupdf`) | Creating PDF invoices |
| Pydantic | Defining and validating structured tool inputs |
| Python standard library (`os`, `datetime`) | Environment access, directory handling, and date/time formatting |

---

## AI Model & API Provider

This project uses GPT-4o through the GapGPT OpenAI-compatible API service.

The model is integrated with `ChatOpenAI` from `langchain-openai`. GapGPT is configured as the API provider through the `base_url` setting.

- **Model:** gpt-4o
- **API provider:** GapGPT
- **API compatibility:** OpenAI-compatible API
- **LangChain integration:** `ChatOpenAI`

The API key is loaded from environment variables using `python-dotenv`.

Example configuration from the project:

```python
model = ChatOpenAI(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.gapgpt.app/v1",
)
```

---

## Project Structure

```text
ai_agent_create_invoice/
├── main.py
├── database/
│   └── database.py
├── invoices/
├── .env
├── .gitignore
└── README.md
```

The `invoices/` directory is created automatically when the application generates a PDF invoice. The database connection is configured in `database/database.py`.

---

## How It Works

The application starts an interactive terminal session. The user sends a natural-language request, and the LangChain agent selects one of the tools configured in the project.

```text
User
 |
 v
LangChain Agent
 |
 +---- create_product
 |
 +---- show_products
 |
 +---- find_product
 |
 +---- create_invoce
          |
          v
        MySQL
          |
          v
     PDF Invoice
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/amin-fakouri/ai_agent_create_invoice.git
cd ai_agent_create_invoice
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install langchain langchain-openai python-dotenv mysql-connector-python pymupdf pydantic
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_gapgpt_api_key
```

Despite the variable name, this key is used with the configured GapGPT endpoint. Do not put your real API key in the repository.

### 5. Set up MySQL

1. Make sure MySQL is installed and running.
2. Create the database you intend to use.
3. Configure the connection details in `database/database.py`.
4. Create the `products` and `invoice` tables with the columns used by the application.

If you include a SQL schema or sample database in the repository, import it into MySQL before starting the application. Do not publish real customer data, private invoices, passwords, or production database contents.

### 6. Run the application

```bash
python main.py
```

The application will start an interactive terminal prompt where you can enter requests for the store assistant.

---

## Example Requests

**Create a product**

```text
Create a product named Wireless Mouse in the Accessories category.
```

**Show products**

```text
Show me all products.
```

**Find a product**

```text
Find Wireless Mouse.
```

**Create an invoice**

```text
Create an invoice for Amin, phone number 09123456789,
and add 2 Wireless Mouse products.
```

The invoice tool asks whether to process the pending invoice as a sale. When a sale is processed, the application calculates the total, updates inventory, and creates a PDF invoice.

---

## Generated PDF Invoices

PDF invoices are saved in the `invoices/` directory. The generated invoice includes:

- Customer name and phone number
- Invoice date
- Product name
- Unit price
- Quantity
- Product total
- Final invoice total

---

## Security Notes

- Keep API keys and database credentials out of source code.
- Add `.env` to `.gitignore`.
- Do not upload real customer names, phone numbers, order records, or private invoices.
- Use sample or test data in a public repository.
- Review the repository for secrets before pushing to GitHub.

---

## Future Improvements

Potential improvements include:

- A web-based user interface
- Support for multiple products in one invoice workflow
- Stock availability validation before completing a sale
- Improved invoice and transaction handling
- Better error handling and logging
- Customer and order history
- Additional store-management tools

---

## Author

**Amin Fakouri**

Laravel Developer | Aspiring AI Engineer

GitHub: [amin-fakouri](https://github.com/amin-fakouri)

This project was developed as a practical exploration of AI agents, tool calling, database integration, and AI-powered business automation.
