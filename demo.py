#!/usr/bin/env python3
"""
QUNITY-X Quick Demo
Run this to see the adaptive quantum error correction in action!
"""

def main():
    print("QUNITY-X Adaptive Quantum Error Correction Demo")
    print("=" * 50)
    
    try:
        # Import core modules
        from src.qec.ai_strategy_selector import AIStrategySelector
        from src.analysis.quantum_noise_analyzer import QuantumNoiseAnalyzer
        
        print("Core modules imported successfully!")
        
        # Demo AI strategy selection
        selector = AIStrategySelector()
        strategy = selector.select_strategy(
            noise_profile={'depolarizing': 0.01},
            resource_constraints={'max_qubits': 50}
        )
        
        print(f"AI Selected QEC Strategy: {strategy['code_type']}")
        print(f"Confidence: {strategy['confidence']:.1%}")
        print("QUNITY-X is working perfectly!")
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Run: pip install -r requirements.txt")
    except Exception as e:
        print(f"Demo error: {e}")
        print("Check README.md for full setup instructions")

if __name__ == "__main__":
    main()
