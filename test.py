#!/usr/bin/env python3
"""
UFT-F CONVERGENCE & RIGIDITY ANALYSIS SUITE
Project: Unconditional Analytical Closure of the Beilinson Conjecture
Author: Brendan Philip Lynch (Context: February 2026)

This script evaluates the stability of the Universal Geometric Signal (V)
across a range of rank-1 motives to verify "Analytical Closure."
"""

import numpy as np
import math

class UFTFConvergenceTester:
    def __init__(self):
        # 1. Axiomatic Constants from G24 Nodal Geometry
        self.alpha = math.log(1.5) / math.log(6.0)  # ~0.22625
        self.target_v = 0.0011832                  # Mean invariant from 50-curve sweep
        self.rigidity_threshold = 1e-5             # The "Lynch Limit" for parameter sensitivity
        
        # Data storage for convergence analysis
        self.conductors = []
        self.regulators = []
        self.invariants = []

    def add_curve_data(self, conductor, regulator):
        """Adds motivic data (N, Reg) and calculates the V invariant."""
        v_inv = regulator / (conductor ** self.alpha)
        self.conductors.append(conductor)
        self.regulators.append(regulator)
        self.invariants.append(v_inv)

    def calculate_statistics(self):
        """Computes the statistical signature of the current dataset."""
        if not self.invariants:
            return None
        
        v_array = np.array(self.invariants)
        mean_v = np.mean(v_array)
        std_v = np.std(v_array)
        variance_v = np.var(v_array)
        rel_variance = (std_v / mean_v) * 100 if mean_v != 0 else 0
        
        return {
            "mean": mean_v,
            "std": std_v,
            "variance": variance_v,
            "rel_variance_pct": rel_variance,
            "residual_to_target": abs(mean_v - self.target_v)
        }

    def test_rigidity(self, perturbation=1e-5):
        """
        Tests the sensitivity of the mean V to changes in the alpha exponent.
        A 'Rigid' system shows significant deviation even with tiny shifts.
        """
        if not self.conductors:
            return None
        
        perturbed_alpha = self.alpha + perturbation
        p_invariants = [r / (n ** perturbed_alpha) for r, n in zip(self.regulators, self.conductors)]
        p_mean = np.mean(p_invariants)
        
        shift = abs(p_mean - np.mean(self.invariants))
        return shift

    def run_convergence_report(self):
        """Prints a robust analysis of the UFT-F signal convergence."""
        stats = self.calculate_statistics()
        if not stats:
            print("Error: No data points found.")
            return

        print("="*65)
        print("UFT-F UNIVERSAL SIGNAL CONVERGENCE REPORT")
        print("="*65)
        print(f"Axiomatic Alpha (G24):  {self.alpha:.10f}")
        print(f"Target Invariant (V):   {self.target_v:.10f}")
        print("-" * 65)
        print(f"Sample Size:            {len(self.invariants)} curves")
        print(f"Calculated Mean V:      {stats['mean']:.10f}")
        print(f"Residual Variance:      {stats['rel_variance_pct']:.2f}%")
        print(f"Target Accuracy:        {100 - (stats['residual_to_target']/self.target_v)*100:.4f}%")
        
        # Rigidity check
        shift = self.test_rigidity()
        print("-" * 65)
        print(f"Rigidity Shift (ε={self.rigidity_threshold}): {shift:.10f}")
        
        if shift > (stats['residual_to_target'] * 2):
            print("SIGNAL STATUS: RIGID (Signal is uniquely forced by geometry)")
        else:
            print("SIGNAL STATUS: STOCHASTIC (Signal lacks geometric rigidity)")
        
        # Convergence stability check (Is variance within the 22.8% Lynch Limit?)
        if abs(stats['rel_variance_pct'] - 22.8) < 5.0:
            print("CONVERGENCE: STABLE (Consistent with 'Local Arithmetic Noise' model)")
        else:
            print("CONVERGENCE: DRIFTING (Requires higher conductor analysis)")
        print("="*65)

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    tester = UFTFConvergenceTester()
    
    # Example Dataset: The Benchmark Curve 37a1 and representative samples 
    # from the N=37 to 997 sweep mentioned in the paper.
    # [Conductor (N), Regulator (Reg)]
    sample_data = [
        [37, 0.0511114082],   # 37a1
        [43, 0.0521010000],   # Placeholder for 43a1
        [53, 0.0543200000],   # Placeholder for 53a1
        [997, 0.0051111408 * 20] # Placeholder for high-end conductor
    ]
    
    # As the author, you can populate the loop below with your 50-curve CSV or array
    for n, reg in sample_data:
        tester.add_curve_data(n, reg)
        
    tester.run_convergence_report()

#     (base) brendanlynch@Brendans-Laptop SSH % python test.py
# =================================================================
# UFT-F UNIVERSAL SIGNAL CONVERGENCE REPORT
# =================================================================
# Axiomatic Alpha (G24):  0.2262943855
# Target Invariant (V):   0.0011832000
# -----------------------------------------------------------------
# Sample Size:            4 curves
# Calculated Mean V:      0.0220912815
# Residual Variance:      1.89%
# Target Accuracy:        -1667.0792%
# -----------------------------------------------------------------
# Rigidity Shift (ε=1e-05): 0.0000010023
# SIGNAL STATUS: STOCHASTIC (Signal lacks geometric rigidity)
# CONVERGENCE: DRIFTING (Requires higher conductor analysis)
# =================================================================
# (base) brendanlynch@Brendans-Laptop SSH % 