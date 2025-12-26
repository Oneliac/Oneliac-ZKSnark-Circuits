# Oneliac ZK Circuits

Zero-knowledge circuits for privacy-preserving healthcare verification.

## Prerequisites

```bash
# Install Circom
npm install -g circom

# Install snarkjs
npm install -g snarkjs
```

## Circuit: Patient Eligibility

Verifies patient eligibility without revealing sensitive data.

**Private Inputs:**
- `patientID` - Patient identifier
- `dateOfBirth` - Birth timestamp
- `insurancePolicyNum` - Policy number
- `medicalHistoryHash` - Hash of medical history

**Public Inputs:**
- `requiredAge` - Minimum age requirement
- `insuranceProviderID` - Provider identifier
- `currentTimestamp` - Current time

**Output:**
- `isEligible` - 1 if eligible, 0 otherwise

## Build

```bash
# Make compile script executable
chmod +x compile.sh

# Compile circuit (downloads Powers of Tau, generates keys)
./compile.sh
```

## Development Mode

For testing without full compilation:

```bash
python generate_mock_artifacts.py
```

This creates mock verification keys in `build/`.

## Output Files

After compilation:
- `eligibility.r1cs` - R1CS constraint system
- `eligibility.wasm` - WASM for witness generation
- `eligibility_final.zkey` - Proving key
- `verification_key.json` - Verification key (used by Solana contract)

## Integration

The verification key is used by:
1. **Solana Contract** - On-chain verification
2. **Python Agents** - Proof generation
