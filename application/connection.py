import json
from pathlib import Path
from web3 import Web3

# Connect to a local Ethereum node
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))

def get_contract_abi():
    certification_json_path = Path('../build/contracts/Certification.json')
    try:
        with open(certification_json_path, 'r') as json_file:
            certification_data = json.load(json_file)
            return certification_data.get('abi', [])
    except FileNotFoundError:
        print(f"Warning: {certification_json_path} not found. Run 'truffle migrate' first.")
        return []

def get_contract_address():
    deployment_config_fpath = Path("../deployment_config.json")
    try:
        with open(deployment_config_fpath, 'r') as json_file:
            address_data = json.load(json_file)
            return address_data.get('Certification')
    except FileNotFoundError:
        print("Warning: deployment_config.json not found. Run 'truffle migrate' first.")
        return None
    except Exception as e:
        print(f"Warning: Could not read deployment_config.json: {e}")
        return None

contract_abi = get_contract_abi()
contract_address = get_contract_address()

# Interact with the smart contract
if contract_address:
    contract = w3.eth.contract(address=contract_address, abi=contract_abi)
else:
    # Placeholder — blockchain features won't work until 'truffle migrate' is run
    contract = None
