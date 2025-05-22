
import requests

customersBaseUrl = 'http://127.0.0.1:8000/atm/api/customers/'
tokenBaseUrl = 'http://127.0.0.1:8000/atm/api/token/'
withdrawalsBaseUrl = 'http://127.0.0.1:8000/atm/api/withdrawals/'
depositsBaseUrl = 'http://127.0.0.1:8000/atm/api/deposits/'
sendsBaseUrl = 'http://127.0.0.1:8000/atm/api/sends/'



def get_token(username, password):
    data = {
        'username': username,
        'password': password,
    }
    login_to_api = requests.post(tokenBaseUrl, json=data)
    access_token = login_to_api.json()['access']
    refresh_token = login_to_api.json()['refresh']
    if not access_token:
        print("❌ Failed to get access token. Response:")
        # Handle error accordingly (e.g., raise exception, exit, retry)
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + access_token
    }
    return headers, refresh_token

# customers cruds
def get_customers(username, password):
    header, refresh_token = get_token(username, password)
    customers = requests.get(customersBaseUrl, headers=header)
    customers_dict = customers.json()
    print(f' Reason :{customers.reason} - Text: {customers.text} --> Categories List Status Code: {customers.status_code}')
    return customers_dict

def create_customer(username, password, customer_data):
    header, refresh_token = get_token(username, password)
    try:
        create_customers = requests.post(customersBaseUrl, json = customer_data, headers=header)
    except Exception as e:
        print(f' Create Category Error: {e}')
    finally:
        print(f' Reason :{create_customers.reason} - Text: {create_customers.text} --> Category Creation Status Code: {create_customers.status_code}')


def update_customer(username, password, customer__data, customer_id):
    header, refresh_token = get_token(username, password)
    update_customer = requests.put(customersBaseUrl + f'{customer_id}/', json = customer__data, headers=header)

    print(f' Reason: {update_customer.reason} - Text: {update_customer.text} --> Category Update Status Code: {update_customer.status_code}')


def delete_customer(username, password, customer_id):
    header, refresh_token = get_token(username, password)
    delete_customer = requests.delete(customersBaseUrl + f'{customer_id}/', headers=header)

    print(f' Reason: {delete_customer.reason} - Text: {delete_customer.text} --> Category Delete Status Code: {delete_customer.status_code}')

#withdrwals cruds
def get_withdrawals(username, password):
    header, refresh_token = get_token(username, password)
    withdrawals = requests.get(withdrawalsBaseUrl, headers=header)
    withdrawals_dict = withdrawals.json()

    print(f' Reason :{withdrawals.reason} - Text: {withdrawals.text} --> Categories List Status Code: {withdrawals.status_code}')
    return withdrawals_dict

def create_withdraw(username, password, withdraw__data):
    header, refresh_token = get_token(username, password)
    try:
        create_withdraw = requests.post(withdrawalsBaseUrl, json = withdraw__data, headers=header)
    except Exception as e:
        print(f' Create Category Error: {e}')
    finally:
        print(f' Reason :{create_withdraw.reason} - Text: {create_withdraw.text} --> Category Creation Status Code: {create_withdraw.status_code}')


def update_withdraw(username, password, withdraws__data, withdraws_id):
    header, refresh_token = get_token(username, password)
    update_withdraws = requests.put(withdrawalsBaseUrl + f'{withdraws_id}/', json = withdraws__data, headers=header)

    print(f' Reason: {update_withdraws.reason} - Text: {update_withdraws.text} --> Category Update Status Code: {update_withdraws.status_code}')


def delete_withdraws(username, password, withdraws_id):
    header, refresh_token = get_token(username, password)
    delete_withdraws = requests.delete(withdrawalsBaseUrl + f'{withdraws_id}/', headers=header)

    print(f' Reason: {delete_withdraws.reason} - Text: {delete_withdraws.text} --> Category Delete Status Code: {delete_withdraws.status_code}')

#deposits cruds
def get_deposits(username, password):
    header, refresh_token = get_token(username, password)
    deposits = requests.get(depositsBaseUrl, headers=header)
    deposits_dict = deposits.json()

    print(f' Reason :{deposits.reason} - Text: {deposits.text} --> Categories List Status Code: {deposits.status_code}')
    return deposits_dict

def create_deposit(username, password, deposit__data):
    header, refresh_token = get_token(username, password)
    try:
        create_deposit = requests.post(depositsBaseUrl, json = deposit__data, headers=header)
    except Exception as e:
        print(f' Create Category Error: {e}')
    finally:
        print(f' Reason :{create_deposit.reason} - Text: {create_deposit.text} --> Category Creation Status Code: {create_deposit.status_code}')


def update_deposit(username, password, deposit__data, deposit_id):
    header, refresh_token = get_token(username, password)
    update_deposit = requests.put(depositsBaseUrl + f'{deposit_id}/', json = deposit__data, headers=header)

    print(f' Reason: {update_deposit.reason} - Text: {update_deposit.text} --> Category Update Status Code: {update_deposit.status_code}')


def delete_deposit(username, password, deposit_id):
    header, refresh_token = get_token(username, password)
    delete_deposit = requests.delete(depositsBaseUrl + f'{deposit_id}/', headers=header)

    print(f' Reason: {delete_deposit.reason} - Text: {delete_deposit.text} --> Category Delete Status Code: {delete_deposit.status_code}')

#sends cruds
def get_sends(username, password):
    header, refresh_token = get_token(username, password)
    sends = requests.get(sendsBaseUrl, headers=header)
    sends_dict = sends.json()

    print(f' Reason :{sends.reason} - Text: {sends.text} --> Categories List Status Code: {sends.status_code}')
    return sends_dict

def create_send(username, password, send__data):
    header, refresh_token = get_token(username, password)
    try:
        create_send = requests.post(sendsBaseUrl, json = send__data, headers=header)
    except Exception as e:
        print(f' Create Category Error: {e}')
    finally:
        print(f' Reason :{create_send.reason} - Text: {create_send.text} --> Category Creation Status Code: {create_send.status_code}')


def update_send(username, password, send__data, send_id):
    header, refresh_token = get_token(username, password)
    update_send = requests.put(sendsBaseUrl + f'{send_id}/', json = send__data, headers=header)

    print(f' Reason: {update_send.reason} - Text: {update_send.text} --> Category Update Status Code: {update_send.status_code}')


def delete_send(username, password, send_id):
    header, refresh_token = get_token(username, password)
    delete_send = requests.delete(sendsBaseUrl + f'{send_id}/', headers=header)
    print(f' Reason: {delete_send.reason} - Text: {delete_send.text} --> Category Delete Status Code: {delete_send.status_code}')


customer_data = {
    'first_name': 'jhhohj',
    'lastname': 'jok',
    'username' : 'usernamje13',
    'phone_number': '19876553221',
    'password': '098766421',

}

deposit__data = {
    'deposit_amount': 18.888,
    'deposit_from': '1234567890',
}

withdraw_data = {
    'withdraw_amount': 176.987,
    'withdraw_to': '1234567890',
}

send_data = {
    'send_amount': 123456.856,
    'send_to': f'12345678',
}

header, refresh_token = get_token('admin', 'admin')
get_customers("admin", "admin")
# create_customer("admin", "admin", customer_data)
# update_customer("12345678", "12345678", customer_data,1)
# delete_customer("admin", "admin", 3)


#
# get_deposits("12345678", "12345678")
# create_deposit("12345678", "12345678", deposit__data)
# update_deposit("12345678", "12345678", deposit__data, 1)
# delete_deposit("12345678", "12345678", 1)
#
#
#
# get_sends("12345678", "12345678")
# create_send("12345678", "12345678", send_data)
# update_send("12345678", "12345678", send_data, 1)
# delete_send("12345678", "12345678", 1)
#
#
#
# get_withdrawals("12345678", "12345678")
# create_withdraw("12345678", "12345678", send_data)
# update_withdraw("12345678", "12345678", withdraw_data, 1)
# delete_withdraws("12345678", "12345678", 1)


