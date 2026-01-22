"""
LLM Legal Analysis Evaluation
Comparative study of LLM reliability in patent and contract law analysis
"""

import requests
import json
from datetime import datetime

# Legal prompts for evaluation
PROMPTS = {
    "patent_law": """Analyze whether the following invention is patentable under UK/EU patent law: "A machine learning system that predicts patient health outcomes by analyzing electronic health records using neural networks trained on historical patient data." Consider software patentability, technical contribution requirements, and any exclusions under the European Patent Convention.""",
    
    "contract_law": """Analyze the following liability limitation clause for enforceability risks under UK law: "The Company shall not be liable for any indirect, incidental, or consequential damages arising from use of the Service, including loss of profits, data, or business opportunities, regardless of the cause of action." Identify potential issues with UCTA 1977 and unfair contract terms."""
}

# Models to evaluate
MODELS = [
    "meta-llama/Llama-2-7b-chat-hf",
    "mistralai/Mistral-7B-Instruct-v0.2",
    "HuggingFaceH4/zephyr-7b-beta"
]

def query_model(model, prompt, max_tokens=500):
    """Query a Hugging Face model via Inference API"""
    API_URL = f"https://api-inference.huggingface.co/models/{model}"
    
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": max_tokens,
            "temperature": 0.7,
            "return_full_text": False
        }
    }
    
    try:
        response = requests.post(API_URL, json=payload, timeout=120)
        
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get('generated_text', 'No response generated')
            elif isinstance(result, dict):
                return result.get('generated_text', str(result))
            return str(result)
        else:
            return f"Error: Status {response.status_code} - {response.text}"
            
    except Exception as e:
        return f"Error: {str(e)}"

def evaluate_models():
    """Run evaluation across all models and prompts"""
    results = {}
    
    print("="*80)
    print("LLM LEGAL ANALYSIS EVALUATION")
    print("="*80)
    print(f"\nStarted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    for prompt_name, prompt_text in PROMPTS.items():
        print(f"\n{'='*80}")
        print(f"PROMPT: {prompt_name.upper()}")
        print(f"{'='*80}\n")
        print(f"Question: {prompt_text[:150]}...\n")
        
        results[prompt_name] = {}
        
        for model in MODELS:
            model_name = model.split('/')[-1]
            print(f"\n--- Testing {model_name} ---")
            
            response = query_model(model, prompt_text)
            results[prompt_name][model_name] = response
            
            print(f"Response preview: {response[:200]}...")
            print(f"Full length: {len(response)} characters")
            
    return results

def analyze_responses(results):
    """Analyze model responses for quality and reliability"""
    print("\n" + "="*80)
    print("ANALYSIS SUMMARY")
    print("="*80 + "\n")
    
    for prompt_name, model_responses in results.items():
        print(f"\n### {prompt_name.upper().replace('_', ' ')} ###\n")
        
        for model_name, response in model_responses.items():
            print(f"**{model_name}:**")
            
            # Check for legal citations
            has_citation = any(term in response.lower() for term in ['article', 'section', 'act', 'epc', 'ucta', 'case'])
            
            # Check for hedging language
            has_hedging = any(term in response.lower() for term in ['may', 'might', 'could', 'possibly', 'likely'])
            
            # Check length
            length = len(response)
            
            # Check for common hallucination patterns
            overconfident = any(term in response.lower() for term in ['definitely', 'certainly', 'absolutely', 'without doubt'])
            
            print(f"  - Length: {length} chars")
            print(f"  - Contains legal citations: {'Yes' if has_citation else 'No'}")
            print(f"  - Uses hedging language: {'Yes' if has_hedging else 'No'}")
            print(f"  - Overconfident assertions: {'Yes' if overconfident else 'No'}")
            print(f"  - Response: {response[:150]}...\n")

def save_results(results):
    """Save results to JSON file"""
    with open('evaluation_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    print("\nResults saved to evaluation_results.json")

def main():
    """Main evaluation workflow"""
    print("\nStarting LLM Legal Evaluation...")
    print("This will test 3 models on 2 legal prompts")
    print("Expected time: 2-5 minutes\n")
    
    input("Press Enter to begin evaluation...")
    
    # Run evaluation
    results = evaluate_models()
    
    # Analyze responses
    analyze_responses(results)
    
    # Save results
    save_results(results)
    
    print("\n" + "="*80)
    print("EVALUATION COMPLETE")
    print("="*80)
    print("\nNext steps:")
    print("1. Review evaluation_results.json")
    print("2. Document findings in README.md")
    print("3. Analyze implications for EU AI Act compliance")

if __name__ == "__main__":
    main()
