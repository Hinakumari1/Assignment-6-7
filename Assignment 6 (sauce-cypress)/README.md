# 🧪 Assignment No. 6 – Cypress Automation  
## SauceDemo UI Test Automation using Cypress

---

## 📘 Project Overview
This project automates **UI testing for the [SauceDemo website](https://www.saucedemo.com)** using **Cypress**.  
It includes comprehensive end-to-end test cases that cover:
- Login functionality (failure and success)
- Homepage validation
- Product navigation
- Cart and sorting validation  

The project follows the **Page Object Model (POM)** structure for maintainability and implements **custom commands** for reusable steps.

---

## 🎯 Learning Objectives
By completing this lab you will learn how to:
1. Set up and configure a Cypress testing framework.  
2. Write automated UI tests for real-world web applications.  
3. Implement the Page Object Model (POM) pattern for clean, scalable tests.  
4. Create custom Cypress commands for reusable test steps.  
5. Validate login, homepage, and product flows on the SauceDemo app.

---

## 🧰 Tools & Technologies
- **Cypress** – End-to-end testing framework  
- **Node.js** – Runtime environment  
- **npm** – Package manager  
- **JavaScript (ES6+)**  
- **Page Object Model (POM)**  
- **Custom Cypress Commands**

---

## 📁 Project Structure
sauce-cypress/
├── cypress/
│ ├── e2e/
│ │ ├── 01_login.cy.js # Login tests
│ │ └── 02_products.cy.js # Product navigation & validation
│ ├── fixtures/
│ │ └── users.json # Test user data
│ ├── pages/
│ │ ├── login.page.js # Login page object
│ │ └── inventory.page.js # Inventory page object
│ └── support/
│ ├── commands.js # Custom reusable commands
│ └── e2e.js # Global support config
├── cypress.config.js # Cypress configuration
├── package.json # Dependencies and scripts
└── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Setup Instructions

### Step 1 – Clone the Repository
```bash
git clone https://github.com/<your-username>/sauce-cypress.git
cd sauce-cypress
Step 2 – Install Dependencies
bash
Copy code
npm install
Step 3 – Verify Cypress Installation
bash
Copy code
npx cypress -v
🚀 Running the Tests
🧭 Interactive Mode (GUI)
bash
Copy code
npm run cypress:open
Opens the Cypress Test Runner.

Choose E2E Testing → Chrome → select test files → run.

⚡ Headless Mode (CLI)
bash
Copy code
npm run test:headless
Executes all tests directly in the terminal (without browser GUI).

🧪 Test Scenarios Implemented
1️⃣ Login Failure Scenario
Navigate to login page.

Enter invalid (locked user) credentials.

Validate error message.

2️⃣ Login Success + Homepage Validation
Login with valid credentials.

Verify URL contains /inventory.html.

Validate homepage title “Products”.

Ensure product list is visible.

3️⃣ Product Navigation & Validation
Validate product count and names.

Open product details and verify info.

Add product to cart and check cart badge.

Sort products by price (Low → High) and verify order.

