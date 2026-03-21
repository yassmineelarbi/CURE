// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/access/AccessControl.sol";

contract ConsentManager is AccessControl {
    bytes32 public constant ADMIN_ROLE = DEFAULT_ADMIN_ROLE;
    bytes32 public constant Patient_ROLE = keccak256("Patient_ROLE");

    struct Consent {
        bool granted;
        uint64 validFrom;
        uint64 validTo; // 0 => illimité
        bytes32 scopeHash; // hash d’un scope: "labs", "imaging", "summary"
    }

    // patient => requester => consent
    mapping(address => mapping(address => Consent)) private consents;

    event ConsentGranted(
        address indexed patient,
        address indexed requester,
        uint64 validFrom,
        uint64 validTo,
        bytes32 scopeHash
    );

    event ConsentRevoked(address indexed patient, address indexed requester);

    constructor(address admin) {
        _grantRole(ADMIN_ROLE, admin);
    }

    // le patient gère ses propres consentements
    function grantConsent(
        address requester,
        uint64 validFrom,
        uint64 validTo,
        bytes32 scopeHash
    ) external onlyRole(Patient_ROLE) {
        require(requester != address(0), "Bad requester");
        require(validTo == 0 || validTo > validFrom, "Bad validity range");

        consents[msg.sender][requester] = Consent({
            granted: true,
            validFrom: validFrom,
            validTo: validTo,
            scopeHash: scopeHash
        });

        emit ConsentGranted(msg.sender, requester, validFrom, validTo, scopeHash);
    }

    function revokeConsent(address requester) external onlyRole(Patient_ROLE) {
        require(consents[msg.sender][requester].granted, "No consent");
        consents[msg.sender][requester].granted = false;
        emit ConsentRevoked(msg.sender, requester);
    }

    function hasValidConsent(address patient, address requester) external view returns (bool) {
        Consent memory c = consents[patient][requester];
        if (!c.granted) return false;

        uint64 nowTs = uint64(block.timestamp);
        if (nowTs < c.validFrom) return false;
        if (c.validTo != 0 && nowTs > c.validTo) return false;

        return true;
    }

    function getConsent(address patient, address requester) external view returns (Consent memory) {
        return consents[patient][requester];
    }

    // attribuer Patient_ROLE aux comptes patients (au début)
    function grantPatientRole(address patient) external onlyRole(ADMIN_ROLE) {
        _grantRole(Patient_ROLE, patient);
    }
}
