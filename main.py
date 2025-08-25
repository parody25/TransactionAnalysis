import json
from datetime import datetime
from collections import defaultdict

def process_bank_transactions(input_data, account_number):
    """
    Process bank transaction data and transform it into the required output format
    """
    # Extract transactions from input data
    transactions = input_data['data']['accountTransaction']
    
    # Calculate account balance (sum of all CR transactions minus DR transactions)
    balance = 0.0
    for transaction in transactions:
        amount = float(transaction['transactionAmount'])
        if transaction['transactionType'] == 'CR':
            balance += amount
        else:
            balance -= amount
    
    # Create account information
    account_info = {
        "number": account_number,
        "balance": round(balance, 2),
        "type": "Savings Account"
    }
    
    # Process transactions for output
    output_transactions = []
    transaction_id = 1
    
    # Map bank descriptions to categories (this would need to be more sophisticated in production)
    category_mapping = {
        'SHOPPING': 'shopping',
        'MALL': 'shopping',
        'RETAIL': 'shopping',
        'GROCERIES': 'grocery',
        'SUPERMARKET': 'grocery',
        'HYPERMARKET': 'grocery',
        'CARREFOUR': 'grocery',
        'LULU': 'grocery',
        'HOSPITAL': 'medical',
        'PHARMACY': 'medical',
        'MEDICAL': 'medical',
        'HEALTH': 'medical',
        'ELECTRICITY': 'utilities',
        'WATER': 'utilities',
        'TELECOM': 'utilities',
        'INTERNET': 'utilities',
        'BILL': 'utilities',
        'RENT': 'housing',
        'SALARY': 'income',
        'FUEL': 'transportation',
        'UBER': 'transportation',
        'RIDE': 'transportation',
        'RESTAURANT': 'dining',
        'COFFEE': 'dining',
        'STARBUCKS': 'dining',
        'AIRLINE': 'travel',
        'HOTEL': 'travel',
        'TRAVEL': 'travel',
        'SUBSCRIPTION': 'entertainment',
        'NETFLIX': 'entertainment',
        'AMAZON': 'entertainment',
        'MEMBERSHIP': 'entertainment'
    }
    
    for transaction in transactions:
        # Determine category based on transaction description
        description = transaction['transactionDesc'].upper()
        category = "others"
        
        for keyword, cat in category_mapping.items():
            if keyword in description:
                category = cat
                break
        
        # Create transaction object
        output_transactions.append({
            "id": transaction_id,
            "name": transaction['transactionDesc'],
            "amount": float(transaction['transactionAmount']),
            "category": category,
            "date": transaction['transactionDate']
        })
        
        transaction_id += 1
    
    # Calculate spend categories statistics
    category_stats = defaultdict(lambda: {'count': 0, 'amount': 0.0})
    
    for transaction in output_transactions:
        if transaction['category'] != 'income':  # Don't count income in spending
            category_stats[transaction['category']]['count'] += 1
            category_stats[transaction['category']]['amount'] += transaction['amount']
    
    # Convert to list format and calculate percentages
    total_spend = sum(stats['amount'] for stats in category_stats.values())
    spend_categories = []
    
    color_mapping = {
        'medical': 'bg-purple-400',
        'grocery': 'bg-purple-400', 
        'shopping': 'bg-purple-300',
        'utilities': 'bg-blue-400',
        'housing': 'bg-red-400',
        'transportation': 'bg-green-400',
        'dining': 'bg-yellow-400',
        'travel': 'bg-indigo-400',
        'entertainment': 'bg-pink-400',
        'others': 'bg-gray-400'
    }
    
    for category, stats in category_stats.items():
        percent = (stats['amount'] / total_spend * 100) if total_spend > 0 else 0
        spend_categories.append({
            "category": category,
            "color": color_mapping.get(category, 'bg-gray-400'),
            "transactionsCount": stats['count'],
            "amount": round(stats['amount'], 2),
            "percent": round(percent, 1)
        })
    
    # Sort spend categories by amount (descending)
    spend_categories.sort(key=lambda x: x['amount'], reverse=True)
    
    # Generate spend trends (placeholder data as we don't have enough info)
    spend_trends = [
        {"value": 10, "label": "May"},
        {"value": 20, "label": "Jun"},
        {"value": 30, "label": "Jul"},
        {"value": 40, "label": "Aug"}
    ]
    
    # Generate pie data (placeholder data)
    pie_data = [
        {
            "value": 96,
            "color": "#009FFF",
            "gradientCenterColor": "#006DFF",
            "category": "",
            "focused": True
        },
        {
            "value": 2,
            "color": "#93FCF8", 
            "gradientCenterColor": "#3BE9DE",
            "category": "",
            "focused": True
        },
        {
            "value": 1,
            "color": "#BDB2FA",
            "gradientCenterColor": "#8F80F3", 
            "category": "",
            "focused": True
        },
        {
            "value": 1,
            "color": "#FFA5BA",
            "gradientCenterColor": "#FF7F97",
            "category": "",
            "focused": True
        }
    ]
    
    # Create final output
    output = {
        "account": account_info,
        "transactions": output_transactions,
        "spendCategories": spend_categories,
        "spendTrends": spend_trends,
        "pieData": pie_data
    }
    
    return output

# Example usage
import json
from datetime import datetime
from collections import defaultdict
import calendar

def process_bank_transactions(input_data, account_number):
    """
    Process bank transaction data and transform it into the required output format
    """
    # Extract transactions from input data
    transactions = input_data['data']['accountTransaction']
    
    # Calculate account balance (sum of all CR transactions minus DR transactions)
    balance = 0.0
    for transaction in transactions:
        amount = float(transaction['transactionAmount'])
        if transaction['transactionType'] == 'CR':
            balance += amount
        else:
            balance -= amount
    
    # Create account information
    account_info = {
        "number": account_number,
        "balance": round(balance, 2),
        "type": "Savings Account"
    }
    
    # Process transactions for output
    output_transactions = []
    transaction_id = 1
    
    # Map bank descriptions to categories
    category_mapping = {
        'SHOPPING': 'shopping',
        'MALL': 'shopping',
        'RETAIL': 'shopping',
        'GROCERIES': 'grocery',
        'SUPERMARKET': 'grocery',
        'HYPERMARKET': 'grocery',
        'CARREFOUR': 'grocery',
        'LULU': 'grocery',
        'HOSPITAL': 'medical',
        'PHARMACY': 'medical',
        'MEDICAL': 'medical',
        'HEALTH': 'medical',
        'ELECTRICITY': 'utilities',
        'WATER': 'utilities',
        'TELECOM': 'utilities',
        'INTERNET': 'utilities',
        'BILL': 'utilities',
        'RENT': 'housing',
        'SALARY': 'income',
        'FUEL': 'transportation',
        'UBER': 'transportation',
        'RIDE': 'transportation',
        'RESTAURANT': 'dining',
        'COFFEE': 'dining',
        'STARBUCKS': 'dining',
        'AIRLINE': 'travel',
        'HOTEL': 'travel',
        'TRAVEL': 'travel',
        'SUBSCRIPTION': 'entertainment',
        'NETFLIX': 'entertainment',
        'AMAZON': 'entertainment',
        'MEMBERSHIP': 'entertainment',
        'CHARGES': 'fees'
    }
    
    # Process each transaction
    for transaction in transactions:
        # Determine category based on transaction description
        description = transaction['transactionDesc'].upper()
        category = "others"
        
        for keyword, cat in category_mapping.items():
            if keyword in description:
                category = cat
                break
        
        # Skip income transactions for spending analysis
        if category != 'income':
            # Create transaction object
            output_transactions.append({
                "id": transaction_id,
                "name": transaction['transactionDesc'],
                "amount": float(transaction['transactionAmount']),
                "category": category,
                "date": transaction['transactionDate']
            })
            
            transaction_id += 1
    
    # Calculate spend categories statistics
    category_stats = defaultdict(lambda: {'count': 0, 'amount': 0.0})
    
    for transaction in output_transactions:
        category_stats[transaction['category']]['count'] += 1
        category_stats[transaction['category']]['amount'] += transaction['amount']
    
    # Convert to list format and calculate percentages
    total_spend = sum(stats['amount'] for stats in category_stats.values())
    spend_categories = []
    
    color_mapping = {
        'medical': 'bg-purple-400',
        'grocery': 'bg-purple-400', 
        'shopping': 'bg-purple-300',
        'utilities': 'bg-blue-400',
        'housing': 'bg-red-400',
        'transportation': 'bg-green-400',
        'dining': 'bg-yellow-400',
        'travel': 'bg-indigo-400',
        'entertainment': 'bg-pink-400',
        'fees': 'bg-gray-400',
        'others': 'bg-gray-400'
    }
    
    for category, stats in category_stats.items():
        percent = (stats['amount'] / total_spend * 100) if total_spend > 0 else 0
        spend_categories.append({
            "category": category,
            "color": color_mapping.get(category, 'bg-gray-400'),
            "transactionsCount": stats['count'],
            "amount": round(stats['amount'], 2),
            "percent": round(percent, 1)
        })
    
    # Sort spend categories by amount (descending)
    spend_categories.sort(key=lambda x: x['amount'], reverse=True)
    
    # Calculate monthly spend trends
    monthly_spend = defaultdict(float)
    month_labels = {}
    
    for transaction in output_transactions:
        date_obj = datetime.strptime(transaction['date'], '%Y-%m-%d')
        month_key = f"{date_obj.year}-{date_obj.month:02d}"
        month_labels[month_key] = calendar.month_abbr[date_obj.month]
        monthly_spend[month_key] += transaction['amount']
    
    # Create spend trends in chronological order
    sorted_months = sorted(monthly_spend.keys())
    spend_trends = []
    
    for month_key in sorted_months:
        spend_trends.append({
            "value": round(monthly_spend[month_key], 2),
            "label": month_labels[month_key]
        })
    
    # Generate pie data based on category percentages
    pie_data = []
    colors = [
        {"color": "#009FFF", "gradientCenterColor": "#006DFF"},
        {"color": "#93FCF8", "gradientCenterColor": "#3BE9DE"},
        {"color": "#BDB2FA", "gradientCenterColor": "#8F80F3"},
        {"color": "#FFA5BA", "gradientCenterColor": "#FF7F97"},
        {"color": "#FFD700", "gradientCenterColor": "#FFA500"},
        {"color": "#98FB98", "gradientCenterColor": "#32CD32"},
        {"color": "#FFB6C1", "gradientCenterColor": "#FF69B4"}
    ]
    
    # Add top categories to pie chart
    for i, category in enumerate(spend_categories[:4]):  # Top 4 categories
        if i < len(colors):
            pie_data.append({
                "value": round(category['percent']),
                "color": colors[i]['color'],
                "gradientCenterColor": colors[i]['gradientCenterColor'],
                "category": category['category'],
                "focused": True
            })
    
    # Add "others" if we have more than 4 categories
    if len(spend_categories) > 4:
        others_percent = 100 - sum(item['value'] for item in pie_data)
        if others_percent > 0:
            pie_data.append({
                "value": round(others_percent),
                "color": "#D3D3D3",
                "gradientCenterColor": "#A9A9A9",
                "category": "others",
                "focused": True
            })
    
    # Create final output
    output = {
        "account": account_info,
        "transactions": output_transactions,
        "spendCategories": spend_categories,
        "spendTrends": spend_trends,
        "pieData": pie_data
    }
    
    return output

if __name__ == "__main__":
    # Load the input data (you would get this from the bank API)
    with open('bank_transactions.json', 'r') as f:
        input_data = json.load(f)
    
    # This would come from the mobile app request
    account_number = "XX 5008"
    
    # Process the data
    output_data = process_bank_transactions(input_data, account_number)
    
    # Convert to JSON string
    output_json = json.dumps(output_data, indent=2)
    
    print(output_json)
    
    # Save to file if needed
    with open('processed_transactions.json', 'w') as f:
        json.dump(output_data, f, indent=2)