# AI Store Assistant

An AI-powered store management assistant built with **Python, LangChain, MySQL, and GPT-4o**.

This project demonstrates how an AI agent can interact with a store database, manage products, create customer invoices, process sales, and generate PDF invoices through natural-language instructions.

The project also includes an initial Telegram bot integration, which is currently under development.

---

## Features

### 1. Product Management
- Create products in the MySQL database.
- Display all available products.
- Search for products by name.
- Generate product descriptions using an LLM.
- Store product information in MySQL.

### 2. Invoice Management
- Find products by name and add them to customer invoices.
- Store customer and product details in MySQL.
- Manage pending invoices and process them as sales.
- Calculate invoice totals.
- Update product inventory after a sale.

### 3. PDF Invoice Generation
- Generate PDF invoices when pending invoices are processed as sales.
- Include customer details, invoice date, product information, quantities, and prices.
- Calculate and display the final invoice amount.
- Save generated PDF files in the `invoices/` directory.

### 4. AI Agent & Tool Calling
- Use a LangChain agent to understand natural-language requests.
- Automatically select and execute appropriate tools.
- Integrate custom Python functions as agent tools.
- Use structured tool arguments validated with Pydantic.
- Connect AI capabilities with database operations.

### 5. Telegram Bot Integration (In Progress)

An initial Telegram bot implementation has been added to the project.

Current status:
- Telegram bot integration code has been developed.
- Telegram-related files are included in the repository.
- Live communication with Telegram is not currently operational.
- The integration is temporarily blocked by network connectivity and proxy configuration issues.

**Note:** Telegram integration is still under development and is not currently available for practical use.

---

## Technologies & Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| LangChain (`langchain`) | Building AI agents and integrating tools |
| LangChain OpenAI (`langchain-openai`) | Connecting the language model through an OpenAI-compatible API |
| GapGPT API | API provider for accessing GPT-4o |
| GPT-4o | Language model configured in the project |
| python-dotenv | Loading environment variables from `.env` |
| mysql-connector-python | Connecting Python to MySQL |
| MySQL | Storing product and invoice data |
| PyMuPDF (`pymupdf`) | Generating PDF invoices |
| Pydantic | Defining and validating structured tool inputs |
| python-telegram-bot | Telegram Bot API integration (in development) |
| Python Standard Library | Environment access, file handling, and date/time operations |

---

## AI Model & API Provider

This project uses **GPT-4o** through the **GapGPT OpenAI-compatible API service**.

The model is integrated using `ChatOpenAI` from `langchain-openai`.

- **Model:** GPT-4o
- **API Provider:** GapGPT
- **API Compatibility:** OpenAI-compatible API
- **LangChain Integration:** `ChatOpenAI`

The API key is loaded from environment variables using `python-dotenv`.

Example configuration:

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
│
├── main.py
├── telegram_bot.py
├── test_telegram.py
│
├── database/
│   └── database.py
│
├── invoices/
│
├── .env
├── .gitignore
└── README.md
```

### Main Files

| File | Description |
|---|---|
| `main.py` | Main application and LangChain agent |
| `telegram_bot.py` | Initial Telegram bot implementation |
| `test_telegram.py` | Telegram integration testing |
| `database/database.py` | MySQL database connection and configuration |
| `invoices/` | Directory for generated PDF invoices |
| `.env` | Environment variables and API credentials |

The `invoices/` directory is used to store generated PDF invoices.

---

## How It Works

The current application provides an interactive terminal interface.

Users send natural-language requests, and the LangChain agent processes them by selecting and executing the appropriate tools.

The agent interacts with the MySQL database to perform supported store-management operations and can generate PDF invoices.

Telegram integration is planned as an additional interaction interface but is not currently operational.

```text
              User
                |
             Terminal
                |
          LangChain Agent
                |
           Agent Tools
                |
              MySQL
                |
        Invoice Processing
                |
           PDF Invoice


      Telegram Bot (In Progress)
                |
       Network / Proxy Issues
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amin-fakouri/ai_agent_create_invoice.git

cd ai_agent_create_invoice
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install langchain langchain-openai python-dotenv mysql-connector-python pymupdf pydantic python-telegram-bot
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_gapgpt_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

Replace the example values with your actual API key and Telegram bot token.

**Important:** Never publish real API keys or bot tokens in a public repository.

### 5. Configure MySQL

1. Make sure MySQL is installed and running.
2. Create the database you intend to use.
3. Configure the database connection in `database/database.py`.
4. Create the `products` and `invoice` tables with the required columns.

Do not use real customer information or production database records in public repositories.

### 6. Run the Application

Start the terminal-based application:

```bash
python main.py
```

Telegram integration is currently under development and is not yet ready for normal use.

---

## Example Requests

The following examples demonstrate natural-language requests for the store assistant.

**Create a Product**

```text
Create a product named Wireless Mouse in the Accessories category.
```

**Show Products**

```text
Show me all products.
```

**Find a Product**

```text
Find Wireless Mouse.
```

**Create an Invoice**

```text
Create an invoice for Amin, phone number 09123456789,
and add 2 Wireless Mouse products.
```

The invoice workflow can process a pending invoice as a sale. When the sale is completed, the application calculates the total, updates inventory, and generates a PDF invoice.

---

## Generated PDF Invoices

PDF invoices are saved in the `invoices/` directory.

Each generated invoice can include:

- Customer name and phone number.
- Invoice date.
- Product name.
- Unit price.
- Quantity.
- Product total.
- Final invoice total.

---

## Security Notes

- Keep API keys and database credentials out of source code.
- Add `.env` to `.gitignore`.
- Never publish Telegram bot tokens.
- Do not upload real customer names, phone numbers, invoices, or private order records.
- Use sample or test data in public repositories.
- Use appropriate database permissions and validate operations before executing them.

---

## Future Improvements

- Complete Telegram bot integration and resolve network/proxy connectivity issues.
- Implement Text-to-SQL for natural-language database queries.
- Add SQL parsing and validation using SQLGlot.
- Develop a web-based user interface.
- Support multiple products in a single invoice workflow.
- Add stock availability validation before completing a sale.
- Improve invoice and transaction handling.
- Add customer and order history management.
- Improve error handling and logging.
- Support additional messaging platforms.

---

## Author

**Amin Fakouri**

Laravel Developer | Aspiring AI Engineer

GitHub: [amin-fakouri](https://github.com/amin-fakouri)

This project was developed as a practical exploration of AI agents, LangChain, tool calling, database integration, and AI-powered business automation.
