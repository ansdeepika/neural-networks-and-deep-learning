
# QUESTION 2 / OR GATE

## Automatic Streetlight Control System

A streetlight should switch ON when a sensor detects darkness, heavy fog or both. It should remain OFF only when there is sufficient daylight and no heavy fog.

Write a Python program that uses the perceptron learning rule to train a single-layer perceptron to control the streetlight.

## Input and Output Specifications

| Input/Output | Condition | Value 0 | Value 1 |
|---|---|---|---|
| x₁ | Darkness | Absent | Present |
| x₂ | Heavy fog | Absent | Present |
| y | Streetlight status | OFF | ON |

## Training Dataset

| x₁ | x₂ | Target output (y) |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

## Initial Parameters

Weights w₁ = 0.2 and w₂ = 0.3, bias b = 0.1, learning rate η = 0.5 and threshold θ = 0. Use a binary step activation function.

## Tasks

1. Train the perceptron using the dataset in the order shown.
2. Apply the perceptron learning rule after each sample to update the weights and bias.
3. Continue training until the perceptron classifies every sample correctly for an entire epoch.
4. Display the final weights, bias and number of epochs required for convergence.
5. Ask the user to enter binary values for darkness and heavy fog. Predict whether the streetlight should be ON or OFF.
