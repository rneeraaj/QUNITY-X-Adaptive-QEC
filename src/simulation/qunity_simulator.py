"""
QUNITY-X Simulator: Main Simulation Engine

Integrates QORION, QLEAF, and QDRIFT into a unified quantum security system.
Provides end-to-end simulation of the complete QUNITY-X architecture.
"""

import asyncio
import json
import time
from typing import Dict, List, Optional, Tuple, Union
from dataclasses import dataclass, field
from datetime import datetime, timedelta
import numpy as np

from ..routing import QorionRouter
from ..encryption import QleafEncryption
from ..drift import QdriftKeyManager


@dataclass
class SimulationConfig:
    """Configuration for QUNITY-X simulation."""
    # QORION settings
    network_size: int = 100
    qubits_per_node: int = 4
    
    # QLEAF settings
    key_size: int = 256
    feedback_interval: float = 1.0
    evolution_threshold: float = 0.1
    
    # QDRIFT settings
    drift_interval: float = 1.0
    max_keys: int = 1000
    
    # Simulation settings
    simulation_duration: int = 300  # seconds
    message_interval: float = 2.0
    enable_attacks: bool = True
    attack_types: List[str] = field(default_factory=lambda: ["grover", "shor", "routing"])


@dataclass
class SimulationResult:
    """Results from QUNITY-X simulation."""
    timestamp: datetime
    total_messages: int
    successful_transmissions: int
    failed_transmissions: int
    attack_attempts: int
    attack_successes: int
    qorion_performance: Dict
    qleaf_performance: Dict
    qdrift_performance: Dict
    overall_security_score: float


class QunitySimulator:
    """
    QUNITY-X Unified Quantum Security Simulator
    
    Integrates all three layers:
    - QORION: Quantum Orbital Irreversible One-Time Network
    - QLEAF: Quantum Living Encryption with Autonomous Feedback
    - QDRIFT: Quantum Drift Time-Domain Key Exchange
    """
    
    def __init__(self, config: Optional[SimulationConfig] = None):
        self.config = config or SimulationConfig()
        
        # Initialize QUNITY-X components
        print(">> Initializing QUNITY-X Simulator...")
        
        self.qorion_router = QorionRouter(
            network_size=self.config.network_size,
            qubits_per_node=self.config.qubits_per_node
        )
        
        self.qleaf_encryption = QleafEncryption(
            key_size=self.config.key_size,
            feedback_interval=self.config.feedback_interval,
            evolution_threshold=self.config.evolution_threshold
        )
        
        self.qdrift_manager = QdriftKeyManager(
            key_size=self.config.key_size,
            drift_interval=self.config.drift_interval,
            max_keys=self.config.max_keys
        )
        
        # Simulation state
        self.is_running = False
        self.simulation_start = None
        self.results: List[SimulationResult] = []
        
        # Message tracking
        self.total_messages = 0
        self.successful_transmissions = 0
        self.failed_transmissions = 0
        self.attack_attempts = 0
        self.attack_successes = 0
        
        print("OK: QUNITY-X Simulator initialized")
    
    async def run_simulation(self) -> List[SimulationResult]:
        """
        Run the complete QUNITY-X simulation.
        
        Returns:
            List[SimulationResult]: Simulation results
        """
        print(f">> Starting QUNITY-X simulation for {self.config.simulation_duration} seconds...")
        
        self.is_running = True
        self.simulation_start = datetime.now()
        
        # Start background tasks
        tasks = [
            asyncio.create_task(self._message_generator()),
            asyncio.create_task(self._attack_simulator()),
            asyncio.create_task(self._performance_monitor()),
            asyncio.create_task(self._system_maintenance())
        ]
        
        # Run simulation for specified duration
        try:
            await asyncio.sleep(self.config.simulation_duration)
        except asyncio.CancelledError:
            print("WARNING: Simulation interrupted")
        
        # Stop simulation
        self.is_running = False
        
        # Cancel background tasks
        for task in tasks:
            task.cancel()
        
        # Wait for tasks to complete
        await asyncio.gather(*tasks, return_exceptions=True)
        
        print(">> QUNITY-X simulation completed")
        return self.results
    
    async def _message_generator(self):
        """Generate and process messages through the QUNITY-X system."""
        while self.is_running:
            try:
                # Generate a message
                message = self._generate_test_message()
                
                # Process through QUNITY-X pipeline
                success = await self._process_message(message)
                
                if success:
                    self.successful_transmissions += 1
                else:
                    self.failed_transmissions += 1
                
                self.total_messages += 1
                
                # Wait for next message
                await asyncio.sleep(self.config.message_interval)
                
            except Exception as e:
                print(f"ERROR: Error in message generation: {e}")
                await asyncio.sleep(1)
    
    async def _process_message(self, message: str) -> bool:
        """
        Process a message through the complete QUNITY-X pipeline.
        
        Args:
            message: Message to process
            
        Returns:
            bool: True if processing was successful
        """
        try:
            # Step 1: QORION Routing
            source_id = "node_001"
            destination_id = "node_050"
            
            path = await self.qorion_router.create_quantum_path(source_id, destination_id)
            if not path:
                return False
            
            # Step 2: QLEAF Encryption
            encrypted_data = await self.qleaf_encryption.encrypt(message)
            if not encrypted_data:
                return False
            
            # Step 3: QDRIFT Key Management
            drift_key = await self.qdrift_manager.generate_drift_key()
            if not drift_key:
                return False
            
            # Step 4: Use the path (simulates transmission)
            path_success = await self.qorion_router.use_path(path.path_id)
            if not path_success:
                return False
            
            # Step 5: Decrypt message (simulates reception)
            try:
                decrypted_message = await self.qleaf_encryption.decrypt(encrypted_data)
                return decrypted_message.decode('utf-8') == message
            except Exception:
                return False
                
        except Exception as e:
            print(f"ERROR: Error processing message: {e}")
            return False
    
    def _generate_test_message(self) -> str:
        """Generate a test message for simulation."""
        messages = [
            "QUNITY-X quantum secure transmission",
            "Top secret military communication",
            "Financial transaction data",
            "Government classified information",
            "Satellite control commands",
            "Blockchain key exchange",
            "Quantum network routing data",
            "Encrypted sensor readings"
        ]
        
        # Add timestamp and random data
        timestamp = datetime.now().isoformat()
        random_data = np.random.bytes(16).hex()
        
        base_message = np.random.choice(messages)
        return f"{base_message} | {timestamp} | {random_data}"
    
    async def _attack_simulator(self):
        """Simulate various attacks on the QUNITY-X system."""
        if not self.config.enable_attacks:
            return
        
        while self.is_running:
            try:
                # Randomly select attack type
                attack_type = np.random.choice(self.config.attack_types)
                
                # Simulate attack
                attack_success = await self._simulate_attack(attack_type)
                
                self.attack_attempts += 1
                if attack_success:
                    self.attack_successes += 1
                
                # Wait for next attack
                await asyncio.sleep(np.random.uniform(5, 15))
                
            except Exception as e:
                print(f"ERROR: Error in attack simulation: {e}")
                await asyncio.sleep(1)
    
    async def _simulate_attack(self, attack_type: str) -> bool:
        """
        Simulate a specific type of attack.
        
        Args:
            attack_type: Type of attack to simulate
            
        Returns:
            bool: True if attack was successful
        """
        try:
            if attack_type == "grover":
                # Simulate Grover's algorithm attack
                return await self._simulate_grover_attack()
            
            elif attack_type == "shor":
                # Simulate Shor's algorithm attack
                return await self._simulate_shor_attack()
            
            elif attack_type == "routing":
                # Simulate routing attack
                return await self._simulate_routing_attack()
            
            else:
                return False
                
        except Exception as e:
            print(f"ERROR: Error simulating {attack_type} attack: {e}")
            return False
    
    async def _simulate_grover_attack(self) -> bool:
        """Simulate Grover's algorithm attack on QLEAF encryption."""
        # Grover's algorithm reduces search space from O(2^n) to O(2^(n/2))
        # QLEAF's living encryption should resist this by evolving keys
        
        # Simulate attack success probability
        # Lower probability for QUNITY-X due to living encryption
        base_success_rate = 0.01  # 1% base success rate
        evolution_factor = 1.0 - (self.qleaf_encryption.evolution_count * 0.1)
        success_rate = base_success_rate * evolution_factor
        
        return np.random.random() < success_rate
    
    async def _simulate_shor_attack(self) -> bool:
        """Simulate Shor's algorithm attack on QDRIFT keys."""
        # Shor's algorithm can factor large numbers efficiently
        # QDRIFT's time-domain randomization should resist this
        
        # Simulate attack success probability
        # Lower probability for QUNITY-X due to time-domain drift
        base_success_rate = 0.005  # 0.5% base success rate
        drift_factor = 1.0 - (len(self.qdrift_manager.drift_history) * 0.05)
        success_rate = base_success_rate * drift_factor
        
        return np.random.random() < success_rate
    
    async def _simulate_routing_attack(self) -> bool:
        """Simulate routing attack on QORION network."""
        # Routing attacks try to intercept or manipulate network paths
        # QORION's one-time paths should resist this
        
        # Simulate attack success probability
        # Very low probability due to one-time use paths
        base_success_rate = 0.001  # 0.1% base success rate
        path_factor = 1.0 - (self.qorion_router.total_paths_created * 0.01)
        success_rate = base_success_rate * path_factor
        
        return np.random.random() < success_rate
    
    async def _performance_monitor(self):
        """Monitor system performance and collect metrics."""
        while self.is_running:
            try:
                # Collect performance metrics
                qorion_stats = self.qorion_router.get_network_status()
                qleaf_stats = await self.qleaf_encryption.get_encryption_status()
                qdrift_stats = self.qdrift_manager.get_drift_statistics()
                
                # Calculate overall security score
                security_score = self._calculate_security_score(
                    qorion_stats, qleaf_stats, qdrift_stats
                )
                
                # Create result
                result = SimulationResult(
                    timestamp=datetime.now(),
                    total_messages=self.total_messages,
                    successful_transmissions=self.successful_transmissions,
                    failed_transmissions=self.failed_transmissions,
                    attack_attempts=self.attack_attempts,
                    attack_successes=self.attack_successes,
                    qorion_performance=qorion_stats,
                    qleaf_performance=qleaf_stats,
                    qdrift_performance=qdrift_stats,
                    overall_security_score=security_score
                )
                
                self.results.append(result)
                
                # Log performance
                if len(self.results) % 10 == 0:  # Every 10 results
                    self._log_performance(result)
                
                # Wait for next monitoring cycle
                await asyncio.sleep(5)
                
            except Exception as e:
                print(f"ERROR: Error in performance monitoring: {e}")
                await asyncio.sleep(1)
    
    def _calculate_security_score(self, 
                                qorion_stats: dict, 
                                qleaf_stats: dict, 
                                qdrift_stats: dict) -> float:
        """
        Calculate overall security score from all components.
        
        Args:
            qorion_stats: QORION performance statistics
            qleaf_stats: QLEAF performance statistics
            qdrift_stats: QDRIFT performance statistics
            
        Returns:
            float: Overall security score (0-1)
        """
        # QORION score (based on entanglement density and active paths)
        qorion_score = qorion_stats.get("entanglement_density", 0.0)
        
        # QLEAF score (based on feedback score and evolution count)
        qleaf_score = qleaf_stats.get("feedback_score", 0.0)
        
        # QDRIFT score (based on clock stability and amplitude variance)
        qdrift_score = qdrift_stats.get("clock_stability", 0.0)
        
        # Attack resistance score
        if self.attack_attempts > 0:
            attack_resistance = 1.0 - (self.attack_successes / self.attack_attempts)
        else:
            attack_resistance = 1.0
        
        # Transmission success rate
        if self.total_messages > 0:
            transmission_success = self.successful_transmissions / self.total_messages
        else:
            transmission_success = 1.0
        
        # Weighted combination
        security_score = (
            0.25 * qorion_score +
            0.25 * qleaf_score +
            0.25 * qdrift_score +
            0.15 * attack_resistance +
            0.10 * transmission_success
        )
        
        return max(0.0, min(1.0, security_score))
    
    def _log_performance(self, result: SimulationResult):
        """Log performance metrics."""
        print(f">> Performance Update:")
        print(f"  Messages: {result.total_messages} (Success: {result.successful_transmissions})")
        print(f"  Attacks: {result.attack_attempts} (Blocked: {result.attack_attempts - result.attack_successes})")
        print(f"  Security Score: {result.overall_security_score:.3f}")
        print(f"  QORION Entanglement: {result.qorion_performance.get('entanglement_density', 0):.3f}")
        print(f"  QLEAF Feedback: {result.qleaf_performance.get('feedback_score', 0):.3f}")
        print(f"  QDRIFT Stability: {result.qdrift_performance.get('clock_stability', 0):.3f}")
    
    async def _system_maintenance(self):
        """Perform system maintenance tasks."""
        while self.is_running:
            try:
                # Cleanup expired paths
                await self.qorion_router.cleanup_expired_paths()
                
                # Force QLEAF evolution if needed
                if self.qleaf_encryption.evolution_count < 5:
                    await self.qleaf_encryption.force_evolution()
                
                # Cleanup expired QDRIFT keys
                await self.qdrift_manager._cleanup_expired_keys()
                
                # Wait for next maintenance cycle
                await asyncio.sleep(30)
                
            except Exception as e:
                print(f"ERROR: Error in system maintenance: {e}")
                await asyncio.sleep(5)
    
    def get_simulation_summary(self) -> dict:
        """Get summary of simulation results."""
        if not self.results:
            return {"status": "no_results"}
        
        # Calculate averages
        security_scores = [r.overall_security_score for r in self.results]
        avg_security = np.mean(security_scores)
        
        # Calculate success rates
        total_messages = self.total_messages
        transmission_success_rate = self.successful_transmissions / total_messages if total_messages > 0 else 0
        
        attack_success_rate = self.attack_successes / self.attack_attempts if self.attack_attempts > 0 else 0
        
        return {
            "simulation_duration": self.config.simulation_duration,
            "total_messages": total_messages,
            "successful_transmissions": self.successful_transmissions,
            "failed_transmissions": self.failed_transmissions,
            "transmission_success_rate": transmission_success_rate,
            "attack_attempts": self.attack_attempts,
            "attack_successes": self.attack_successes,
            "attack_success_rate": attack_success_rate,
            "average_security_score": avg_security,
            "min_security_score": np.min(security_scores),
            "max_security_score": np.max(security_scores),
            "security_score_std": np.std(security_scores),
            "qorion_paths_created": self.qorion_router.total_paths_created,
            "qleaf_evolutions": self.qleaf_encryption.evolution_count,
            "qdrift_keys_generated": self.qdrift_manager.metrics.total_keys_generated
        }
    
    def export_results(self, filename: str):
        """Export simulation results to JSON file."""
        summary = self.get_simulation_summary()
        
        # Convert results to serializable format
        serializable_results = []
        for result in self.results:
            serializable_result = {
                "timestamp": result.timestamp.isoformat(),
                "total_messages": result.total_messages,
                "successful_transmissions": result.successful_transmissions,
                "failed_transmissions": result.failed_transmissions,
                "attack_attempts": result.attack_attempts,
                "attack_successes": result.attack_successes,
                "qorion_performance": result.qorion_performance,
                "qleaf_performance": result.qleaf_performance,
                "qdrift_performance": result.qdrift_performance,
                "overall_security_score": result.overall_security_score
            }
            serializable_results.append(serializable_result)
        
        export_data = {
            "simulation_config": {
                "network_size": self.config.network_size,
                "key_size": self.config.key_size,
                "simulation_duration": self.config.simulation_duration,
                "enable_attacks": self.config.enable_attacks
            },
            "summary": summary,
            "results": serializable_results
        }
        
        with open(filename, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        print(f">> Results exported to {filename}")
    
    async def shutdown(self):
        """Shutdown the simulator and cleanup resources."""
        print(">> Shutting down QUNITY-X Simulator...")
        
        self.is_running = False
        
        # Shutdown components
        await self.qorion_router.route_manager.shutdown()
        
        print("OK: QUNITY-X Simulator shutdown complete") 