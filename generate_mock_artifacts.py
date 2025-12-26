# Copyright 2025 Raza Ahmad. Licensed under Apache 2.0.

"""
Generate mock Groth16 artifacts for development.
In production, use: circom + snarkjs + ceremony for real proving/verifying keys.
"""

import json
import os
from pathlib import Path

def generate_mock_artifacts():
    """Generate mock Groth16 proving/verifying key artifacts."""

    build_dir = Path(__file__).parent / "build"
    build_dir.mkdir(exist_ok=True)

    vk_json = {
        "protocol": "groth16",
        "curve": "bn128",
        "nPublic": 3,
        "vk_alpha_1": [
            "20881961517175400040736011061313933718236052753712147273201869859254079368675",
            "9262547503642131121432685975572202308758993505644037141076429651485449034447",
            "1"
        ],
        "vk_beta_2": [
            [
                "6375614351688725206403015374283393846137385387536021372791840898638533154726",
                "4511626834534870392383736537800771691835404534158926993080821786766510102630"
            ],
            [
                "10307601595873709700152284273816112254676147701191060464309835616691702963480",
                "7817230099345225621852433634993555811003947744717645179637560635884330382960"
            ],
            ["1", "0"]
        ],
        "vk_gamma_2": [
            [
                "10857046999023057135944570762232829481370756359578518086990519993285655852570",
                "11559732032986387107991004021392285783925812861821192530917403151452391805634"
            ],
            [
                "8495653923123431417604973247212409418986837873622013878588533147770022651490",
                "16798108137837310896154408485843033708626110116031868342845695511937071075741"
            ],
            ["1", "0"]
        ],
        "vk_delta_2": [
            [
                "10857046999023057135944570762232829481370756359578518086990519993285655852570",
                "11559732032986387107991004021392285783925812861821192530917403151452391805634"
            ],
            [
                "8495653923123431417604973247212409418986837873622013878588533147770022651490",
                "16798108137837310896154408485843033708626110116031868342845695511937071075741"
            ],
            ["1", "0"]
        ],
        "vk_gamma_abc": [
            [
                "11559732032986387107991004021392285783925812861821192530917403151452391805634",
                "10857046999023057135944570762232829481370756359578518086990519993285655852570"
            ],
            [
                "8495653923123431417604973247212409418986837873622013878588533147770022651490",
                "16798108137837310896154408485843033708626110116031868342845695511937071075741"
            ],
            [
                "10307601595873709700152284273816112254676147701191060464309835616691702963480",
                "7817230099345225621852433634993555811003947744717645179637560635884330382960"
            ]
        ]
    }

    vk_path = build_dir / "verification_key.json"
    with open(vk_path, "w") as f:
        json.dump(vk_json, f, indent=2)
    print(f"Generated: {vk_path}")

    metadata = {
        "circuit": "eligibility",
        "version": "1.0",
        "status": "DEVELOPMENT (mock artifacts)",
        "description": "Patient eligibility verification circuit (Groth16 on BN254)",
        "inputs": {
            "private": ["patientID", "dateOfBirth", "insurancePolicyNum", "medicalHistoryHash"],
            "public": ["requiredAge", "insuranceProviderID", "currentTimestamp"]
        },
        "output": "isEligible (0 or 1)"
    }

    metadata_path = build_dir / "circuit_metadata.json"
    with open(metadata_path, "w") as f:
        json.dump(metadata, f, indent=2)
    print(f"Generated: {metadata_path}")

if __name__ == "__main__":
    generate_mock_artifacts()
    print("Mock artifacts generated successfully!")
