import requests
import json
import warnings

# Suppress warnings for a cleaner UI
warnings.filterwarnings("ignore")

# --- Configuration ---
# The URL of your running FastAPI service
# Adjust the port if your server is running on a different one
API_URL = "http://127.0.0.1:8000/api/v1/query"

def run_policy_analysis():
    """
    Sends a POST request with a specific PDF URL and a list of questions
    to the FastAPI server and prints the structured response.
    """
    pdf_url = "https://hackrx.blob.core.windows.net/assets/Arogya%20Sanjeevani%20Policy%20-%20CIN%20-%20U10200WB1906GOI001713%201.pdf?sv=2023-01-03&st=2025-07-21T08%3A29%3A02Z&se=2025-09-22T08%3A29%3A00Z&sr=b&sp=r&sig=nzrz1K9Iurt%2BBXom%2FB%2BMPTFMFP3PRnIvEsipAX10Ig4%3D"
    
    questions = [
        "What is the definition of 'Accident' in this policy?",
        "What are the eligibility criteria for a dependent child?",
        "What is the waiting period for pre-existing diseases (PED)?",
        "Does this policy cover expenses for cataract surgery?",
        "How is 'Hospitalisation' defined?",
        "Is there a cumulative bonus offered in this policy?",
        "What is the maximum room rent covered under this policy?",
        "What are some of the permanent exclusions from the policy coverage?",
        "How is the 'Sum Insured' determined for a family floater policy?",
        "Does the policy cover dental treatments?"
    ]

    payload = {
        "documents": pdf_url,
        "questions": questions
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    try:
        print("--- Sending POST request to the API ---")
        response = requests.post(API_URL, headers=headers, data=json.dumps(payload), timeout=300)
        
        response.raise_for_status()

        response_data = response.json()
        print("\n--- API Response ---")
        print(json.dumps(response_data, indent=2))
        
    except requests.exceptions.RequestException as e:
        print(f"\nError: An error occurred while making the request.")
        print(f"Details: {e}")
        print("Please ensure your FastAPI server is running and accessible at the specified URL.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if _name_ == "_main_":
    run_policy_analysis()