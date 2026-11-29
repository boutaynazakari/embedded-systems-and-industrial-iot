# Driver Fatigue Detection using TinyML

> **Academic embedded-AI project**  
> **Technologies:** ESP32-CAM · CNN · Python · TensorFlow Lite Micro · INT8 quantization

## Overview

A CNN-based driver-fatigue detection project trained on an image dataset and deployed as a quantized model on an ESP32-CAM.

## Scope and documented facts

- Training dataset: 4,000 images.
- Quantized model size reported in the CV: 60 KB.
- Reported accuracy: 87%.
- Target platform: ESP32-CAM.

## Repository structure

```text
03-driver-fatigue-detection-tinyml/
├── README.md
├── src/          # Add your original source code
├── docs/         # Diagrams, report extracts you may share, test protocol
├── results/      # Plots and measured results
└── references/   # Links to external technical references
```

## Reproducibility checklist

- [ ] Add original source files / model files
- [ ] Add wiring diagram or model architecture
- [ ] Document software versions and hardware configuration
- [ ] Explain how to build/run the project
- [ ] Add genuine test results and screenshots
- [ ] State known limitations

## Important scope note

The original training notebook, dataset, CNN architecture and firmware were not supplied in the CV. Add your actual files and explain the train/validation/test split before claiming reproducibility. Do not use the generic TensorFlow person-detection model as proof of your fatigue classifier.

## Public technical references

The links below are **learning references and examples**, not evidence that their code was written by me. Review each repository's license before reusing any code.

- [tflite-micro](https://github.com/tensorflow/tflite-micro)
- [esp-tflite-micro](https://github.com/espressif/esp-tflite-micro)
- [tensorflow-arduino-examples](https://github.com/antmicro/tensorflow-arduino-examples)

## Author

**Boutayna Zakari** · ENSAM Casablanca
