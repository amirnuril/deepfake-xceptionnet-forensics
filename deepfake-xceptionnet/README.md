# Deepfake Forensic Discriminator with XceptionNet 🕵️‍♂️🤖

## Overview
This repository contains a machine learning pipeline for detecting deepfake videos, specifically focusing on human post-processing manipulations. The system leverages **Transfer Learning** using the **XceptionNet** architecture to classify videos as authentic or manipulated.

## 🧠 Methodology
1. **Data Preprocessing:** Extracting frames from video sequences using OpenCV and isolating the region of interest for forensic analysis.
2. **Model Architecture:** Implementing a **Forensic Discriminator** by fine-tuning a pre-trained **XceptionNet** model. This architecture is highly effective at capturing subtle spatial manipulation artifacts and post-processing traces.
3. **Training & Evaluation:** Conducted via **Google Colab** to handle intensive deep learning computations efficiently.

## 📊 Key Results
* Successfully deployed a robust CNN pipeline based on Xception.
* Extracted and processed highly nuanced facial data to distinguish between real and AI-generated anomalies.

## 🛠️ Tech Stack
* Python 3.x
* TensorFlow / Keras (Xception module)
* OpenCV (Computer Vision)
* Google Colab