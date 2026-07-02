#!/usr/bin/env python
"""Accessing individual model signals.

CMASleepWakeModel exposes several signals as properties:
  - c : Cortisol
  - m : Melatonin
  - a : Adiponectin
  - L : Light (photoperiod)
  - I_S : Secreted insulin
  - I_E : Effective insulin
  - g  : Per-meal glucose components
  - G  : Total glucose
  - g_instant : Instantaneous glucose
"""

from pfun_cma_model import CMASleepWakeModel


def inspect_signals():
    model = CMASleepWakeModel(N=24)

    print(f"{'Signal':<12} {'Shape':<10} {'Min':<10} {'Max':<10} {'Mean':<10}")
    print("-" * 52)
    for name in ("c", "m", "a", "L", "I_S", "I_E", "g_instant"):
        signal = getattr(model, name)
        print(
            f"{name:<12} {str(signal.shape):<10}"
            f"{signal.min():<10.4f} {signal.max():<10.4f} {signal.mean():<10.4f}"
        )

    print(f"\nPer-meal glucose components (g): {model.g.shape}")
    print(f"Number of meals: {model.n_meals}")
    print(f"Meal times (tM): {model.tM}")
    print(f"Meal duration per meal (taug): {model.taug}")


def integrated_metrics():
    model = CMASleepWakeModel(N=1024)
    print(f"\nMorning insulin (I_S, 4-13h):  {model.I_morning:.4f}")
    print(f"Evening insulin (I_S, 16-3h):   {model.I_evening:.4f}")
    print(f"Morning glucose (g, 4-13h):     {model.g_morning:.4f}")
    print(f"Evening glucose (g, 16-3h):     {model.g_evening:.4f}")


if __name__ == "__main__":
    inspect_signals()
    integrated_metrics()
