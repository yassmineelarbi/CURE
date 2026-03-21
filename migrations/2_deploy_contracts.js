const IdentityRegistry = artifacts.require("IdentityRegistry");
const ConsentManager = artifacts.require("ConsentManager");
const AuditTrail = artifacts.require("AuditTrail");

module.exports = async function (deployer, network, accounts) {
  const admin = accounts[0];

  // 1) Déployer IdentityRegistry (admin)
  await deployer.deploy(IdentityRegistry, admin, { gas: 6700000 });
  const id = await IdentityRegistry.deployed();

  // 2) Déployer ConsentManager en lui passant l'adresse de IdentityRegistry
  await deployer.deploy(ConsentManager, admin, { gas: 6700000 });
  const cm = await ConsentManager.deployed();

  // 3) Déployer AuditTrail (admin)
  await deployer.deploy(AuditTrail, admin, { gas: 6700000 });
  const at = await AuditTrail.deployed();

  // Afficher les adresses 
  console.log("IdentityRegistry:", id.address);
  console.log("ConsentManager:", cm.address);
  console.log("AuditTrail:", at.address);
};
