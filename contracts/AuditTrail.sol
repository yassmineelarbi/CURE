// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/access/AccessControl.sol";

contract AuditTrail is AccessControl {
    bytes32 public constant ADMIN_ROLE = DEFAULT_ADMIN_ROLE;
    bytes32 public constant WRITER_ROLE = keccak256("WRITER_ROLE"); // backend/orchestrateur autorisé

    // actionType examples: "RECORD_CREATED", "RECORD_UPDATED", "CONSENT_CHECKED"
    event AuditLog(
        address indexed actor,
        address indexed patient,
        bytes32 indexed actionType,
        bytes32 fhirRefHash,   // hash de la référence FHIR (DocumentReference.id)
        bytes32 ipfsRefHash,   // hash de la référence IPFS (CID)
        uint256 timestamp
    );

    constructor(address admin) {
        _grantRole(ADMIN_ROLE, admin);
        _grantRole(WRITER_ROLE, admin);
    }

    function log(
    address actor,
    address patient,
    bytes32 actionType,
    bytes32 fhirRefHash,
    bytes32 ipfsRefHash
) external onlyRole(WRITER_ROLE) {
    emit AuditLog(actor, patient, actionType, fhirRefHash, ipfsRefHash, block.timestamp);
}

    function grantWriter(address writer) external onlyRole(ADMIN_ROLE) {
        _grantRole(WRITER_ROLE, writer);
    }
}
