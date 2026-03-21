// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/access/AccessControl.sol";

contract IdentityRegistry is AccessControl {
    bytes32 public constant ADMIN_ROLE = DEFAULT_ADMIN_ROLE;
    bytes32 public constant Medecin_ROLE = keccak256("Medecin_ROLE");
    bytes32 public constant Hopital_ROLE = keccak256("Hopital_ROLE");
    bytes32 public constant Patient_ROLE = keccak256("Patient_ROLE");

    struct Identity {
        bool exists; // évite les faux comptes
        bool active; // désactivation sans suppression
        bytes32 metadataHash; // hash d’infos off-chain
    }

    mapping(address => Identity) private identities; // une identité blockchain = une clé publique

    event IdentityRegistered(address indexed account, bytes32 indexed role, bytes32 metadataHash); 
    event IdentityStatusChanged(address indexed account, bool active);
    event IdentityMetadataUpdated(address indexed account, bytes32 newMetadataHash);

    constructor(address admin) {
        require(admin != address(0), "BAD_ADMIN");
        _grantRole(ADMIN_ROLE, admin);
    } // on définit l’administrateur initial

    function registerIdentity(
        address account,
        bytes32 role,
        bytes32 metadataHash
    ) external onlyRole(ADMIN_ROLE) {
        require(account != address(0), "BAD_ADDRESS");
        require(!identities[account].exists, "Identity already exists");
         require(
            role == Medecin_ROLE || role == Hopital_ROLE || role == Patient_ROLE,
            "INVALID_ROLE"
        );
        identities[account] = Identity({ exists: true, active: true, metadataHash: metadataHash }); // enregistrement d’une identité active par défaut et empeche la duplication d'identités 

        _grantRole(role, account);
        emit IdentityRegistered(account, role, metadataHash);
    } // attribution du rôle

    function setActive(address account, bool active) external onlyRole(ADMIN_ROLE) {
        require(identities[account].exists, "Unknown identity");
        identities[account].active = active;
        emit IdentityStatusChanged(account, active);
    } 

    function updateMetadata(bytes32 newMetadataHash) external {
        require(identities[msg.sender].exists, "Unknown identity");
        identities[msg.sender].metadataHash = newMetadataHash;
        emit IdentityMetadataUpdated(msg.sender, newMetadataHash);
    } // Chaque utilisateur gère ses propres infos

    // fonctions de lecture

    function isActive(address account) external view returns (bool) {
        return identities[account].exists && identities[account].active;
    } // vérif si un médecin est actif

    function getMetadataHash(address account) external view returns (bytes32) {
        require(identities[account].exists, "Unknown identity");
        return identities[account].metadataHash;
    } // vérif si un établissement est valide
}
