# Finominal Portfolio Optimizer

## Overview

Finominal Portfolio Optimizer is a FastAPI-based portfolio optimization service that analyzes historical fund returns and generates optimized portfolio allocations using multiple portfolio construction strategies.

The application loads historical fund return data from Excel, calculates portfolio statistics, and produces optimized portfolio weights while supporting portfolio constraints such as minimum and maximum security weights.

---

## Features

### Portfolio Optimization Strategies

#### 1. Equal Weight

Allocates the same percentage weight to every security in the portfolio.

Example:

| Ticker | Weight |
| ------ | ------ |
| SPY    | 33.33% |
| AGG    | 33.33% |
| GLD    | 33.33% |

---

#### 2. Risk Parity

Allocates weights such that each asset contributes equally to total portfolio risk.

Uses:

* Covariance Matrix
* Portfolio Volatility
* Risk Contribution

---

#### 3. Minimum Volatility

Finds the portfolio allocation that minimizes overall portfolio volatility.

Uses:

* Historical returns
* Covariance matrix
* Constrained optimization (SLSQP)

---

#### 4. Maximum Sharpe Ratio

Finds the portfolio allocation that maximizes the Sharpe Ratio.

Assumptions:

* Risk-free rate = 0

Uses:

Sharpe Ratio = Portfolio Return / Portfolio Volatility

---

#### 5. Minimum Drawdown

Finds the portfolio allocation that minimizes historical maximum drawdown.

Uses:

* Historical cumulative returns
* Running peak values
* Drawdown analysis

---

## Supported Constraints

### Security-Level Constraints

| Constraint     | Status    |
| -------------- | --------- |
| Minimum Weight | Supported |
| Maximum Weight | Supported |

Example:

```json
{
  "constraints": {
    "min_weight": 20,
    "max_weight": 60
  }
}
```

The optimizer ensures:

```text
20% <= Asset Weight <= 60%
```

for every security.

---

## Project Structure

```text
app/
│
├── api/
│   └── optimizer.py
│
├── core/
│   ├── constraints.py
│   ├── data_loader.py
│   ├── optimizer_factory.py
│   └── portfolio_math.py
│
├── schemas/
│   ├── request.py
│   └── response.py
│
├── strategies/
│   ├── equal_weight.py
│   ├── risk_parity.py
│   ├── min_volatility.py
│   ├── max_sharpe.py
│   └── min_drawdown.py
│
├── data/
│   └── Data.xlsx
│
└── main.py
```

---

## Architecture

```text
Client Request
      │
      ▼
FastAPI Endpoint
      │
      ▼
Request Validation
      │
      ▼
Data Loader
      │
      ▼
Returns Matrix
      │
      ▼
Selected Optimization Strategy
      │
      ▼
Portfolio Optimization
      │
      ▼
Allocation Changes Response
```

---

## API Endpoint

### Optimize Portfolio

```http
POST /optimize
```

---

## Test 1 - Equal Weight

```json
{
  "strategy": "EQUAL_WEIGHT",
  "portfolio": [
    {
      "ticker": "SPY",
      "weight": 70
    },
    {
      "ticker": "AGG",
      "weight": 30
    }
  ]
}
```

## Test 2 - Risk Parity

```json
{
  "strategy": "RISK_PARITY",
  "portfolio": [
    {
      "ticker": "VEA",
      "weight": 50
    },
    {
      "ticker": "AGG",
      "weight": 50
    }
  ]
}
```

## Test 4 - Max Sharpe

```json
{
  "strategy": "MAX_SHARPE",
  "portfolio": [
    {
      "ticker": "SPY",
      "weight": 33.33
    },
    {
      "ticker": "AGG",
      "weight": 33.33
    },
    {
      "ticker": "GLD",
      "weight": 33.34
    }
  ]
}
```
## Test 5

```json
{
  "strategy": "MIN_VOLATILITY",
  "portfolio": [
    {
      "ticker": "SPY",
      "weight": 33.33
    },
    {
      "ticker": "AGG",
      "weight": 33.33
    },
    {
      "ticker": "GLD",
      "weight": 33.34
    }
  ],
  "constraints": {
    "min_weight": 20,
    "max_weight": 60
  }
}
```

---

## Sample Response

```json
{
  "optimization_strategy": "MIN_VOLATILITY",
  "allocation_changes": [
    {
      "ticker": "SPY",
      "security_name": "State Street SPDR S&P 500 ETF Trust",
      "current_weight": 33.33,
      "optimized_weight": 20.0,
      "change": -13.33
    },
    {
      "ticker": "AGG",
      "security_name": "iShares Core US Aggregate Bond ETF",
      "current_weight": 33.33,
      "optimized_weight": 60.0,
      "change": 26.67
    },
    {
      "ticker": "GLD",
      "security_name": "SPDR Gold Shares",
      "current_weight": 33.34,
      "optimized_weight": 20.0,
      "change": -13.34
    }
  ]
}
```

## Test 5 - Min Drawdown
```json
{
  "strategy": "MIN_DRAWDOWN",
  "portfolio": [
    {
      "ticker": "SPY",
      "weight": 33.33
    },
    {
      "ticker": "AGG",
      "weight": 33.33
    },
    {
      "ticker": "GLD",
      "weight": 33.34
    }
  ]
}
```

## Test 6 - Constraints
```json
{
  "strategy": "MIN_VOLATILITY",
  "portfolio": [
    {
      "ticker": "SPY",
      "weight": 33.33
    },
    {
      "ticker": "AGG",
      "weight": 33.33
    },
    {
      "ticker": "GLD",
      "weight": 33.34
    }
  ],
  "constraints": {
    "min_weight": 20,
    "max_weight": 60
  }
}
---

## Portfolio Analytics

The application calculates:

* Historical Return Matrix
* Covariance Matrix
* Portfolio Volatility
* Risk Contributions
* Sharpe Ratio
* Maximum Drawdown

---

## Technologies Used

### Backend

* Python 3.13
* FastAPI
* Pydantic

### Data Processing

* Pandas
* NumPy

### Optimization

* SciPy (SLSQP Optimizer)

### API Testing

* Swagger UI
* OpenAPI

---

## Running the Project

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start API

```bash
uvicorn app.main:app --reload
```

---

## Swagger Documentation

After starting the server:

```text
http://127.0.0.1:8000/docs
```

---

## Optimization Strategies Implemented

| Strategy              | Implemented |
| --------------------- | ----------- |
| Equal Weight          | Yes         |
| Risk Parity           | Yes         |
| Minimize Drawdown     | Yes         |
| Minimize Volatility   | Yes         |
| Maximize Sharpe Ratio | Yes         |

---

## Future Improvements

* Factor Exposure Optimization
* Factor Beta Analysis
* Dividend Yield Constraints
* CAGR Constraints
* Volatility Range Constraints
* Portfolio Backtesting
* Efficient Frontier Visualization

---

## Author

Raj Singh

Portfolio Optimization Assignment Submission

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd portfolio-optimizer
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Application

```bash
uvicorn app.main:app --reload
```

### 6. Open Swagger UI

```text
http://127.0.0.1:8000/docs
```
## Supported Optimization Strategies

- Equal Weight
- Risk Parity
- Minimum Volatility
- Maximum Sharpe Ratio
- Minimum Drawdown

## Supported Constraints

- Minimum Weight
- Maximum Weight
