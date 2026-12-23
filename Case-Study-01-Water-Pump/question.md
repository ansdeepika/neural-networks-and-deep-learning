
# QUESTION 1 / AND GATE

## Automatic Water Pump Control System

A water pump supplies water to an overhead tank. The pump should switch ON only when the overhead tank’s water level is low and the underground tank has sufficient water. Otherwise, it should remain OFF.

Write a Python program that uses the perceptron learning rule to train a single-layer perceptron to control the water pump.

## Input and Output Specifications

| Input/Output | Condition | Value 0 | Value 1 |
|---|---|---|---|
| x₁ | Overhead tank water level | Sufficient | Low |
| x₂ | Underground tank water availability | Insufficient | Sufficient |
| y | Water pump status | OFF | ON |

## Training Dataset

| x₁ | x₂ | Target output (y) |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## Initial Parameters

Weights w₁ = 0.2 and w₂ = 0.3, bias b = 0.1, learning rate η = 0.5 and threshold θ = 0. Use a binary step activation function.

## Tasks

1. Train the perceptron using the dataset in the order shown.
2. Apply the perceptron learning rule after each sample to update the weights and bias.
3. Continue training until the perceptron classifies every sample correctly for an entire epoch.
4. Display the final weights, bias and number of epochs required for convergence.
5. Ask the user to enter binary values for the overhead tank water level and underground tank water availability. Predict whether the water pump should be ON or OFF.
